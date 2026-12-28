#!/usr/bin/env python3
"""Trading Memory store (tm.py) v1.0.0 - structured, auditable trading journal.

Python 3 standard library only (sqlite3, json, csv, hashlib, decimal).
Every command prints JSON. Every write runs in one SQLite transaction and is
then re-read from a *fresh* connection; the verified ID is printed.
This tool never places, modifies or cancels orders and makes no network calls.

Store location (first match wins):
  1. --db PATH
  2. TM_DB environment variable
  3. $TM_HOME/journal.db, where TM_HOME defaults to /workspace/trading-memory
     (a generic default for the current user's own workspace, not a dependency).

Safety rules for the store:
  - 'init' is idempotent: an existing compatible store is left untouched.
  - 'init' refuses (non-zero exit, nothing changed, nothing deleted) when the
    path holds a non-Trading-Memory file or an unknown/higher schema version, or
    when the target directory contains unrelated files.
  - 'check-compat' reports compatibility without changing anything.
  - This version performs no schema migrations. Any future migration must be
    preceded by a verified backup ('backup').
"""
import argparse, csv, datetime as dt, hashlib, io, json, os, sqlite3, sys, uuid
from decimal import Decimal, ROUND_HALF_EVEN, getcontext

getcontext().prec = 34
TM_VERSION = "1.0.0"
SCHEMA_VERSION = 1
# Generic default only (the current user's own workspace). Override with TM_HOME, TM_DB or --db.
DEFAULT_TM_HOME = "/workspace/trading-memory"
STORE_KINDS = ("personal", "synthetic_test")
# Names that may already exist in the store directory before a first 'init'. Anything else => refuse.
INIT_ALLOWED_ENTRIES = ("tm.py", "backups", "exports", "schema")
SQLITE_MAGIC = b"SQLite format 3\x00"
REQUIRED_TRIGGERS = ("events_no_update", "events_no_delete", "lessons_no_update", "strategies_no_update",
                     "original_plan_guard")


def default_db():
    """Resolve the store path when --db is not given: TM_DB, else $TM_HOME/journal.db."""
    if os.environ.get("TM_DB"):
        return os.environ["TM_DB"]
    return os.path.join(os.environ.get("TM_HOME") or DEFAULT_TM_HOME, "journal.db")

STATUSES = ["idea", "draft", "planned", "open", "partial", "closed", "rejected", "deferred", "paper"]
HOLDING = ["intraday", "swing", "position", "long_term", "unknown"]
MARKET_TYPES = ["spot", "perpetual", "future", "share", "option", "inverse_perpetual", "inverse_future", "other", "unknown"]
DIRECTIONS = ["long", "short", "none", "unknown"]
GROUPS = ["context", "thesis", "plan", "decision", "execution", "outcome", "reflection"]
LESSON_STATUS = ["hypothesis", "provisional_pattern", "prospectively_supported", "contradicted", "retired"]
# Evidence freshness limits by holding period (seconds). Older than this => STALE for that decision.
FRESHNESS = {"intraday": 3600, "swing": 86400, "position": 7 * 86400, "long_term": 30 * 86400, "unknown": 86400}
# Fields an actionable plan must have (spec E); missing => incomplete, never execution-ready.
ACTIONABLE_REQUIRED = [("context", "instrument"), ("context", "holding_period"), ("thesis", "trigger"),
                       ("plan", "invalidation"), ("plan", "risk_basis")]
R_CONVENTION = ("fees-exclusive initial risk: initial_risk = |weighted entry price - ORIGINAL pre-trade stop| x entered "
                "quantity x multiplier; fees/funding are NOT added to the risk denominator; net R = net P&L / initial_risk")
PRE_TRADE = ("idea", "draft", "planned", "deferred", "paper")

SCHEMA_SQL = r"""
CREATE TABLE IF NOT EXISTS schema_version (version INTEGER PRIMARY KEY, applied_at TEXT NOT NULL, note TEXT);
CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE IF NOT EXISTS profile_entries (
  entry_id INTEGER PRIMARY KEY AUTOINCREMENT, key TEXT NOT NULL, value_json TEXT, source TEXT, reason TEXT,
  recorded_at TEXT NOT NULL, synthetic INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS strategies (
  strategy_id TEXT NOT NULL, version INTEGER NOT NULL, name TEXT NOT NULL, asset_universe TEXT, holding_period TEXT,
  setup_definitions TEXT, entry_rules TEXT, exit_rules TEXT, exclusions TEXT, risk_rules TEXT, abstain_conditions TEXT,
  unvalidated INTEGER NOT NULL DEFAULT 1, status TEXT NOT NULL DEFAULT 'draft',
  user_approved INTEGER NOT NULL DEFAULT 0, effective_from TEXT NOT NULL, recorded_at TEXT NOT NULL,
  prior_version INTEGER, change_reason TEXT, synthetic INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (strategy_id, version));
CREATE TABLE IF NOT EXISTS episodes (
  episode_id TEXT PRIMARY KEY, strategy_id TEXT, strategy_version INTEGER,
  instrument TEXT, instrument_class TEXT, venue TEXT, market_type TEXT, quote_currency TEXT,
  direction TEXT, status TEXT NOT NULL, holding_period TEXT, regime TEXT, catalyst_type TEXT,
  is_paper INTEGER NOT NULL DEFAULT 0, retrospective INTEGER NOT NULL DEFAULT 0, user_input TEXT,
  context_json TEXT, thesis_json TEXT, plan_json TEXT, original_plan_json TEXT,
  decision_json TEXT, execution_json TEXT, outcome_json TEXT, reflection_json TEXT,
  complete INTEGER NOT NULL DEFAULT 0, missing_fields TEXT,
  decision_time TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL,
  outcome_recorded_at TEXT, reflection_recorded_at TEXT, closed_at TEXT,
  source TEXT, synthetic INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS events (
  event_id INTEGER PRIMARY KEY AUTOINCREMENT, episode_id TEXT NOT NULL, event_type TEXT NOT NULL,
  field TEXT, old_value_json TEXT, new_value_json TEXT, occurred_at TEXT, recorded_at TEXT NOT NULL,
  source TEXT NOT NULL, reason TEXT, synthetic INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS clarifications (
  clarification_id TEXT PRIMARY KEY, episode_id TEXT NOT NULL, field TEXT NOT NULL, raw_text TEXT,
  candidates_json TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'unconfirmed', resolved_value_json TEXT,
  recorded_at TEXT NOT NULL, resolved_at TEXT, synthetic INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS import_batches (
  batch_id TEXT PRIMARY KEY, source_file TEXT, source_sha256 TEXT, imported_at TEXT NOT NULL,
  report_json TEXT, synthetic INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS import_rows (
  import_key TEXT PRIMARY KEY, batch_id TEXT NOT NULL, row_number INTEGER, row_type TEXT NOT NULL,
  disposition TEXT NOT NULL, reason TEXT, raw_json TEXT NOT NULL, recorded_at TEXT NOT NULL,
  synthetic INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS fills (
  fill_id TEXT PRIMARY KEY, episode_id TEXT NOT NULL, import_key TEXT UNIQUE, side TEXT NOT NULL,
  qty TEXT NOT NULL, price TEXT NOT NULL, fee TEXT NOT NULL DEFAULT '0', fee_currency TEXT,
  filled_at TEXT NOT NULL, order_id TEXT, confirmed INTEGER NOT NULL DEFAULT 1, source TEXT NOT NULL,
  recorded_at TEXT NOT NULL, synthetic INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS cash_flows (
  cash_flow_id TEXT PRIMARY KEY, episode_id TEXT, import_key TEXT UNIQUE, kind TEXT NOT NULL,
  amount TEXT NOT NULL, currency TEXT, occurred_at TEXT, source TEXT, recorded_at TEXT NOT NULL,
  synthetic INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS evidence (
  evidence_id TEXT PRIMARY KEY, episode_id TEXT, source_url TEXT, file_ref TEXT, published_at TEXT,
  data_as_of TEXT, retrieved_at TEXT NOT NULL, finding TEXT NOT NULL, reliability TEXT, claim_supported TEXT,
  verification_status TEXT NOT NULL DEFAULT 'unverified', is_rumour INTEGER NOT NULL DEFAULT 0,
  date_kind TEXT, recorded_at TEXT NOT NULL, synthetic INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS lessons (
  lesson_id TEXT NOT NULL, version INTEGER NOT NULL, proposition TEXT NOT NULL, scope_json TEXT,
  supporting_ids_json TEXT NOT NULL, contradicting_ids_json TEXT NOT NULL, sample_size INTEGER NOT NULL,
  status TEXT NOT NULL, uncertainty TEXT, test_plan TEXT, limitations TEXT, cross_strategy_justification TEXT,
  review_date TEXT, revision_reason TEXT, recorded_at TEXT NOT NULL, synthetic INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (lesson_id, version));
CREATE TABLE IF NOT EXISTS reviews (
  review_id TEXT PRIMARY KEY, scope_json TEXT, included_ids_json TEXT, exclusions_json TEXT,
  calculations_json TEXT, findings TEXT, proposed_changes TEXT, recorded_at TEXT NOT NULL,
  synthetic INTEGER NOT NULL DEFAULT 0);
CREATE INDEX IF NOT EXISTS ix_ep_strategy ON episodes(strategy_id, holding_period, status);
CREATE INDEX IF NOT EXISTS ix_ev_episode ON events(episode_id);
CREATE INDEX IF NOT EXISTS ix_fill_episode ON fills(episode_id);
CREATE TRIGGER IF NOT EXISTS events_no_update BEFORE UPDATE ON events
  BEGIN SELECT RAISE(ABORT, 'events are append-only'); END;
CREATE TRIGGER IF NOT EXISTS events_no_delete BEFORE DELETE ON events
  WHEN (SELECT value FROM meta WHERE key='delete_authorised') IS NOT '1'
  BEGIN SELECT RAISE(ABORT, 'events can only be removed by the scoped delete command'); END;
CREATE TRIGGER IF NOT EXISTS lessons_no_update BEFORE UPDATE ON lessons
  BEGIN SELECT RAISE(ABORT, 'lesson versions are immutable; add a revision'); END;
CREATE TRIGGER IF NOT EXISTS strategies_no_update BEFORE UPDATE ON strategies
  BEGIN SELECT RAISE(ABORT, 'strategy versions are immutable; add a new version'); END;
CREATE TRIGGER IF NOT EXISTS original_plan_guard BEFORE UPDATE OF original_plan_json ON episodes
  WHEN NEW.status NOT IN ('idea','draft','planned','deferred','paper')
  BEGIN SELECT RAISE(ABORT, 'original pre-trade plan cannot change after the trade is open'); END;
"""

class TMError(Exception):
    pass

# ---------------------------------------------------------------- helpers
def now_utc():
    # TM_TEST_CLOCK is honoured ONLY for synthetic_test stores (checked in connect()).
    tc = os.environ.get("TM_TEST_CLOCK")
    if tc and os.environ.get("_TM_SYNTHETIC_OK") == "1":
        return norm_ts(tc)
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")

def norm_ts(s):
    """Normalise an ISO timestamp to UTC 'Z'. Naive timestamps are rejected (timezone must be explicit)."""
    if s is None or s == "":
        return None
    t = s.strip().replace("Z", "+00:00")
    if len(t) == 10:
        t += "T00:00:00+00:00"
    d = dt.datetime.fromisoformat(t)
    if d.tzinfo is None:
        raise TMError(f"timestamp '{s}' has no timezone; supply an offset or Z")
    return d.astimezone(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")

def parse_ts(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))

def D(x):
    return None if x is None or x == "" else Decimal(str(x))

def fmt(d):
    if d is None:
        return None
    d = d.quantize(Decimal("0.00000001"), rounding=ROUND_HALF_EVEN).normalize()
    return format(d, "f")

def jd(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False)

def jl(s, default=None):
    return default if s is None else json.loads(s)

def new_id(prefix):
    return f"{prefix}-{dt.datetime.now(dt.timezone.utc).strftime('%Y%m%d')}-{uuid.uuid4().hex[:8].upper()}"

def out(obj):
    print(json.dumps(obj, indent=2, ensure_ascii=False, default=str))

def connect(db, must_exist=True):
    if must_exist and not os.path.exists(db):
        raise TMError(f"RECOVERY WARNING: configured store not found at {db}. Not creating a new empty journal silently. "
                      f"Restore from backups/ or exports/, or run 'init' deliberately.")
    if must_exist:
        info = inspect_store(db)
        if not info["compatible"]:
            raise TMError(f"INCOMPATIBLE STORE at {db}: {info.get('reason')} (state={info['state']}). "
                          "Nothing was changed. Run 'check-compat' for details; no migration is performed.")
    con = sqlite3.connect(db, timeout=10, isolation_level=None)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL")
    try:
        k = con.execute("SELECT value FROM meta WHERE key='store_kind'").fetchone()
        os.environ["_TM_SYNTHETIC_OK"] = "1" if (k and k[0] == "synthetic_test") else "0"
        if os.environ.get("TM_SYNTHETIC_RUN") == "1" and k and k[0] == "personal":
            raise TMError(f"SAFETY STOP: synthetic test run pointed at a PERSONAL store ({db}); refusing to touch it")
    except sqlite3.Error:
        os.environ["_TM_SYNTHETIC_OK"] = "0"
    return con

class Tx:
    """BEGIN IMMEDIATE ... COMMIT/ROLLBACK (single writer, atomic)."""
    def __init__(self, con):
        self.con = con
    def __enter__(self):
        self.con.execute("BEGIN IMMEDIATE")
        return self.con
    def __exit__(self, et, ev, tb):
        self.con.execute("COMMIT" if et is None else "ROLLBACK")
        return False

def store_kind(con):
    r = con.execute("SELECT value FROM meta WHERE key='store_kind'").fetchone()
    return r["value"] if r else None

def synthetic_flag(con):
    return 1 if store_kind(con) == "synthetic_test" else 0

def verify(db, table, where, params, label):
    """Reopen the database with a brand-new connection and confirm the record exists."""
    con2 = sqlite3.connect(db)
    con2.row_factory = sqlite3.Row
    row = con2.execute(f"SELECT * FROM {table} WHERE {where}", params).fetchone()
    con2.close()
    if row is None:
        raise TMError(f"PERSISTENCE FAILURE: {label} was NOT found after reopening {db}. Treat as NOT SAVED.")
    return dict(row)

TABLES = ["schema_version", "meta", "profile_entries", "strategies", "episodes", "events", "clarifications", "import_batches",
          "import_rows", "fills", "cash_flows", "evidence", "lessons", "reviews"]

def record_counts(con):
    return {t: con.execute(f"SELECT COUNT(*) c FROM {t}").fetchone()["c"] for t in TABLES if t not in ("schema_version", "meta")}

def _ro_uri(db):
    """Read-only SQLite URI. A WAL-mode file with no -wal sidecar is opened 'immutable' so that
    inspection does not leave -wal/-shm files behind; otherwise plain read-only mode is used."""
    p = os.path.abspath(db).replace("%", "%25").replace("?", "%3f").replace("#", "%23")
    with open(db, "rb") as f:
        head = f.read(20)
    wal_mode = len(head) >= 20 and head[18] == 2
    if wal_mode and not os.path.exists(db + "-wal"):
        return f"file:{p}?mode=ro&immutable=1"
    return f"file:{p}?mode=ro"

def inspect_store(db, counts=False):
    """Read-only inspection of a store path. Never creates, writes, migrates or deletes anything.
    state: absent | compatible | not_a_file | not_trading_memory | unsupported_schema_version |
           incomplete_schema | unreadable"""
    r = {"db": os.path.abspath(db), "tm_version": TM_VERSION, "supported_schema_version": SCHEMA_VERSION,
         "exists": os.path.exists(db), "compatible": False}
    if not r["exists"]:
        r.update(state="absent", reason="no file at this path")
        return r
    if not os.path.isfile(db):
        r.update(state="not_a_file", reason="path exists but is not a regular file")
        return r
    with open(db, "rb") as f:
        head = f.read(16)
    if head != SQLITE_MAGIC:
        r.update(state="not_trading_memory", reason="file is not an SQLite database (or is empty)")
        return r
    try:
        con = sqlite3.connect(_ro_uri(db), uri=True)
        con.row_factory = sqlite3.Row
        try:
            names = {(x["type"], x["name"]) for x in con.execute("SELECT type, name FROM sqlite_master")}
            tables = {n for (t, n) in names if t == "table"}
            triggers = {n for (t, n) in names if t == "trigger"}
            if not {"meta", "schema_version"} <= tables:
                r.update(state="not_trading_memory", reason="SQLite file without Trading Memory meta/schema_version tables")
                return r
            k = con.execute("SELECT value FROM meta WHERE key='store_kind'").fetchone()
            kind = k["value"] if k else None
            r["store_kind"] = kind
            if kind not in STORE_KINDS:
                r.update(state="not_trading_memory", reason=f"meta.store_kind is {kind!r}, not a Trading Memory store kind")
                return r
            versions = sorted(x[0] for x in con.execute("SELECT version FROM schema_version"))
            r["schema_versions"] = versions
            if not versions or max(versions) > SCHEMA_VERSION or SCHEMA_VERSION not in versions:
                r.update(state="unsupported_schema_version",
                         reason=f"schema versions {versions}; this tm.py supports only version {SCHEMA_VERSION}")
                return r
            r["schema_version"] = max(versions)
            missing = sorted(set(TABLES) - tables) + sorted(set(REQUIRED_TRIGGERS) - triggers)
            if missing:
                r.update(state="incomplete_schema", reason=f"missing tables/triggers: {missing}")
                return r
            if counts:
                r["record_counts"] = record_counts(con)
            r.update(state="compatible", compatible=True, reason="valid Trading Memory store, schema version supported")
            return r
        finally:
            con.close()
    except sqlite3.Error as ex:
        r.update(state="unreadable", compatible=False, reason=f"SQLite error while reading: {ex}")
        return r

def dir_check(db):
    """May a NEW store be created in the directory of `db`? Only if the directory is missing, empty,
    already contains a Trading Memory store, or holds only tm.py / backups / exports / schema / README*."""
    d = os.path.dirname(os.path.abspath(db))
    r = {"dir": d, "exists": os.path.exists(d)}
    if not r["exists"]:
        r.update(ok=True, unrelated=[], note="directory will be created")
        return r
    if not os.path.isdir(d):
        r.update(ok=False, unrelated=[], note="path is not a directory")
        return r
    base = os.path.basename(db)
    own = {base, base + "-wal", base + "-shm", base + "-journal"}
    unrelated, tm_stores = [], []
    for n in sorted(os.listdir(d)):
        full = os.path.join(d, n)
        if n in own or n in INIT_ALLOWED_ENTRIES or n.upper().startswith("README"):
            continue
        if os.path.isfile(full) and inspect_store(full)["compatible"]:
            tm_stores.append(n)
            continue
        if tm_stores and any(n in (t + "-wal", t + "-shm", t + "-journal") for t in tm_stores):
            continue
        unrelated.append(n)
    r.update(ok=not unrelated, unrelated=unrelated[:25], unrelated_count=len(unrelated), existing_tm_stores=tm_stores)
    return r

# ---------------------------------------------------------------- init / status
def cmd_init(a):
    db = a.db
    info = inspect_store(db, counts=True)
    if info["state"] == "compatible":
        if os.environ.get("TM_SYNTHETIC_RUN") == "1" and info["store_kind"] == "personal":
            raise TMError(f"SAFETY STOP: synthetic test run pointed at a PERSONAL store ({db}); refusing to touch it")
        if info["store_kind"] != a.kind:
            raise TMError(f"store at {db} is kind '{info['store_kind']}', refusing to relabel it as '{a.kind}'. Nothing was changed.")
        out({"ok": True, "action": "none", "db": info["db"], "existed_before": True, "store_kind": info["store_kind"],
             "schema_version": info["schema_version"], "record_counts": info["record_counts"], "tm_version": TM_VERSION,
             "message": "Existing compatible Trading Memory store found. Nothing was changed (no re-init, no overwrite)."})
        return
    if info["state"] != "absent":
        raise TMError(f"REFUSED: {db} exists but {info['reason']} (state={info['state']}). Nothing was changed: "
                      "no overwrite, no migration, nothing deleted. Back up or export it with a compatible tool, "
                      "or choose another path (--db, TM_DB or TM_HOME).")
    dc = dir_check(db)
    if not dc["ok"]:
        raise TMError(f"REFUSED: directory {dc['dir']} is not empty and contains unrelated entries "
                      f"{dc['unrelated']}{' ...' if dc.get('unrelated_count', 0) > len(dc['unrelated']) else ''}. "
                      "Nothing was changed or deleted. Use an empty or new directory (set TM_HOME or --db).")
    os.makedirs(dc["dir"], exist_ok=True)
    fd = os.open(db, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)  # never clobber a file created meanwhile
    os.close(fd)
    con = sqlite3.connect(db, timeout=10, isolation_level=None)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL")
    con.executescript(SCHEMA_SQL)
    with Tx(con):
        con.execute("INSERT INTO meta(key,value) VALUES('store_kind',?)", (a.kind,))
        con.execute("INSERT INTO meta(key,value) VALUES('created_at',?)", (now_utc(),))
        con.execute("INSERT INTO meta(key,value) VALUES('delete_authorised','0')")
        con.execute("INSERT INTO meta(key,value) VALUES('created_by_tm_version',?)", (TM_VERSION,))
        con.execute("INSERT INTO schema_version VALUES(?,?,?)", (SCHEMA_VERSION, now_utc(), "initial schema"))
    con.close()
    v = verify(db, "schema_version", "version=?", (SCHEMA_VERSION,), "schema_version")
    after = inspect_store(db, counts=True)
    if not after["compatible"]:
        raise TMError(f"PERSISTENCE FAILURE: new store at {db} did not verify: {after.get('reason')}")
    out({"ok": True, "action": "created", "db": after["db"], "existed_before": False, "store_kind": after["store_kind"],
         "schema_version": v["version"], "record_counts": after["record_counts"], "tm_version": TM_VERSION})

def cmd_check_compat(a):
    info = inspect_store(a.db, counts=True)
    info["changed_nothing"] = True
    info["migration"] = ("none performed; tm.py " + TM_VERSION + " never migrates. Any future migration requires "
                         "a verified backup first ('backup').")
    if info["state"] == "absent":
        dc = dir_check(a.db)
        info["directory"] = dc
        info["init_would"] = ("create a new empty store" if dc["ok"] else
                              "REFUSE: directory contains unrelated entries")
        ok = dc["ok"]
    elif info["compatible"]:
        info["init_would"] = "do nothing (existing compatible store is kept as is)"
        ok = True
    else:
        info["init_would"] = "REFUSE: existing file is not a compatible Trading Memory store"
        ok = False
    out(info)
    if not ok:
        sys.exit(3)

def cmd_version(a):
    here = os.path.abspath(__file__)
    try:
        with open(here, "rb") as f:
            self_sha = hashlib.sha256(f.read()).hexdigest()
    except OSError:
        self_sha = None
    out({"tm_version": TM_VERSION, "schema_version": SCHEMA_VERSION, "file": here, "file_sha256": self_sha,
         "python": sys.version.split()[0], "sqlite": sqlite3.sqlite_version, "resolved_db": os.path.abspath(a.db)})

def cmd_status(a):
    con = connect(a.db)
    out({"db": os.path.abspath(a.db), "store_kind": store_kind(con),
         "schema_versions": [dict(r) for r in con.execute("SELECT * FROM schema_version")],
         "integrity": con.execute("PRAGMA integrity_check").fetchone()[0], "record_counts": record_counts(con)})

def cmd_print_schema(a):
    print(f"-- Trading Memory schema v{SCHEMA_VERSION} (empty; no data)\n" + SCHEMA_SQL.strip())

# ---------------------------------------------------------------- profile & strategies
def cmd_set_profile(a):
    con = connect(a.db)
    with Tx(con):
        cur = con.execute("INSERT INTO profile_entries(key,value_json,source,reason,recorded_at,synthetic) VALUES(?,?,?,?,?,?)",
                          (a.key, jd(a.value), a.source, a.reason, now_utc(), synthetic_flag(con)))
        eid = cur.lastrowid
    v = verify(a.db, "profile_entries", "entry_id=?", (eid,), "profile entry")
    out({"saved_and_verified": True, "profile_entry_id": v["entry_id"], "key": v["key"], "value": jl(v["value_json"])})

def cmd_show_profile(a):
    con = connect(a.db)
    rows = con.execute("SELECT * FROM profile_entries ORDER BY entry_id").fetchall()
    cur = {r["key"]: {"value": jl(r["value_json"]), "recorded_at": r["recorded_at"], "entry_id": r["entry_id"]} for r in rows}
    out({"current_profile": cur, "history_entries": len(rows), "exists": bool(rows)})

def cmd_add_strategy(a):
    con = connect(a.db)
    ts = now_utc()
    with Tx(con):
        if a.strategy_id:
            sid = a.strategy_id
            prev = con.execute("SELECT MAX(version) m FROM strategies WHERE strategy_id=?", (sid,)).fetchone()["m"]
        else:
            sid, prev = new_id("STR"), None
        version = (prev or 0) + 1
        status = "active" if a.user_approved else ("proposed" if prev else "draft")
        con.execute("""INSERT INTO strategies(strategy_id,version,name,asset_universe,holding_period,setup_definitions,
            entry_rules,exit_rules,exclusions,risk_rules,abstain_conditions,unvalidated,status,user_approved,effective_from,
            recorded_at,prior_version,change_reason,synthetic) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (sid, version, a.name, a.asset_universe, a.holding_period, a.setup, a.entry_rules, a.exit_rules, a.exclusions,
             a.risk_rules, a.abstain, 0 if a.validated_evidence else 1, status, 1 if a.user_approved else 0,
             norm_ts(a.effective_from) or ts, ts, prev, a.reason, synthetic_flag(con)))
    v = verify(a.db, "strategies", "strategy_id=? AND version=?", (sid, version), "strategy")
    out({"saved_and_verified": True, "strategy_id": sid, "version": version, "status": v["status"],
         "unvalidated": bool(v["unvalidated"]), "prior_version_retained": prev,
         "note": "New drafts are unvalidated hypotheses; a rule change is active only with --user-approved."})

def cmd_show_strategy(a):
    con = connect(a.db)
    rows = [dict(r) for r in con.execute("SELECT * FROM strategies WHERE strategy_id=? ORDER BY version", (a.strategy_id,))]
    if not rows:
        raise TMError(f"strategy {a.strategy_id} not found")
    active = [r for r in rows if r["status"] == "active"]
    out({"strategy_id": a.strategy_id, "current_active_version": active[-1]["version"] if active else None, "versions": rows})

def cmd_list_strategies(a):
    con = connect(a.db)
    out([dict(r) for r in con.execute("SELECT strategy_id,version,name,holding_period,status,unvalidated,effective_from FROM strategies ORDER BY strategy_id,version")])

# ---------------------------------------------------------------- episodes
def parse_kv(items):
    d = {}
    for it in items or []:
        if "=" not in it:
            raise TMError(f"expected key=value, got '{it}'")
        k, v = it.split("=", 1)
        d[k.strip()] = None if v.strip().lower() in ("", "null", "unknown") else v.strip()
    return d

def completeness(ep):
    missing = []
    for g, f in ACTIONABLE_REQUIRED:
        val = (ep.get(g) or {}).get(f)
        if f == "instrument":
            val = val or ep.get("instrument")
        if f == "holding_period" and not val and ep.get("holding_period") not in (None, "unknown"):
            val = ep.get("holding_period")
        if val in (None, "", "unknown"):
            missing.append(f"{g}.{f}")
    return (0 if missing else 1), missing

def load_episode(con, eid):
    r = con.execute("SELECT * FROM episodes WHERE episode_id=?", (eid,)).fetchone()
    if not r:
        raise TMError(f"episode {eid} not found (no record with this ID in this store)")
    e = dict(r)
    for g in GROUPS + ["original_plan"]:
        e[g] = jl(e.pop(g + "_json"), {})
    e["missing_fields"] = jl(e["missing_fields"], [])
    for b in ("complete", "is_paper", "retrospective", "synthetic"):
        e[b] = bool(e[b])
    return e

def add_event(con, eid, etype, field, old, new, source, reason, occurred_at=None):
    con.execute("""INSERT INTO events(episode_id,event_type,field,old_value_json,new_value_json,occurred_at,recorded_at,
        source,reason,synthetic) VALUES(?,?,?,?,?,?,?,?,?,?)""",
        (eid, etype, field, jd(old), jd(new), occurred_at, now_utc(), source, reason, synthetic_flag(con)))

def cmd_capture(a):
    con = connect(a.db)
    ts = now_utc()
    groups = {g: parse_kv(getattr(a, g)) for g in GROUPS}
    if groups["outcome"]:
        raise TMError("outcome cannot be supplied at capture; it is computed from confirmed fills by 'close'")
    if a.instrument:
        groups["context"].setdefault("instrument", a.instrument)
    if a.holding_period:
        groups["context"].setdefault("holding_period", a.holding_period)
    if a.status in ("open", "partial", "closed"):
        raise TMError("capture cannot create an open/closed trade: a trade becomes open only via confirmed fills "
                      "or an explicit 'set-status --user-confirmed'. An intention is not an execution.")
    amb = []
    for spec in a.ambiguous or []:
        f, c = spec.split("=", 1)
        g, k = f.split(".", 1) if "." in f else ("plan", f)
        amb.append((f"{g}.{k}", [x.strip() for x in c.split("|")]))
        groups.setdefault(g, {})[k] = None  # ambiguous value is NOT stored as a confirmed value
    ep = {"instrument": a.instrument, "holding_period": a.holding_period or "unknown", **groups}
    complete, missing = completeness(ep)
    for f, _ in amb:
        missing.append(f"{f} (ambiguous, unconfirmed)")
        complete = 0
    eid = a.episode_id or new_id("EP")
    with Tx(con):
        con.execute("""INSERT INTO episodes(episode_id,strategy_id,strategy_version,instrument,instrument_class,venue,market_type,
            quote_currency,direction,status,holding_period,regime,catalyst_type,is_paper,retrospective,user_input,context_json,
            thesis_json,plan_json,original_plan_json,decision_json,execution_json,outcome_json,reflection_json,complete,
            missing_fields,decision_time,created_at,updated_at,source,synthetic) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (eid, a.strategy_id, a.strategy_version, a.instrument, a.instrument_class, a.venue, a.market_type, a.quote_currency,
             a.direction, a.status, a.holding_period or "unknown", a.regime, a.catalyst_type, 1 if a.paper else 0,
             1 if a.retrospective else 0, a.text, jd(groups["context"]), jd(groups["thesis"]), jd(groups["plan"]),
             jd(groups["plan"]), jd(groups["decision"]), jd(groups["execution"]), jd({}), jd(groups["reflection"]),
             complete, jd(missing), norm_ts(a.decision_time) or ts, ts, ts, a.source, synthetic_flag(con)))
        add_event(con, eid, "created", None, None, {"status": a.status, "plan": groups["plan"]}, a.source,
                  "initial capture" + (" (retrospective recollection, recorded now)" if a.retrospective else ""))
        for f, cands in amb:
            con.execute("""INSERT INTO clarifications(clarification_id,episode_id,field,raw_text,candidates_json,status,
                recorded_at,synthetic) VALUES(?,?,?,?,?,'unconfirmed',?,?)""", (new_id("CLR"), eid, f, a.text, jd(cands), ts, synthetic_flag(con)))
    v = verify(a.db, "episodes", "episode_id=?", (eid,), "episode")
    clar = [dict(r) for r in connect(a.db).execute("SELECT clarification_id,field,candidates_json,status FROM clarifications WHERE episode_id=?", (eid,))]
    out({"saved_and_verified": True, "episode_id": v["episode_id"], "status": v["status"],
         "complete": bool(v["complete"]), "missing_critical_fields": jl(v["missing_fields"]),
         "execution_ready": False if not v["complete"] else "capture-complete only; not a profitability forecast",
         "unconfirmed_clarifications": clar, "plan_stored": jl(v["plan_json"]), "thesis_stored": jl(v["thesis_json"])})

def _recompute_completeness(con, e):
    comp, miss = completeness(e)
    open_clar = con.execute("SELECT field FROM clarifications WHERE episode_id=? AND status='unconfirmed'", (e["episode_id"],)).fetchall()
    if open_clar:
        comp = 0
        miss += [f"{r['field']} (ambiguous, unconfirmed)" for r in open_clar]
    return comp, miss

def cmd_amend(a):
    con = connect(a.db)
    if a.group not in GROUPS:
        raise TMError(f"group must be one of {GROUPS}")
    if a.group == "outcome":
        raise TMError("outcome is computed by 'close'; it cannot be amended by hand")
    with Tx(con):
        e = load_episode(con, a.episode_id)
        grp = dict(e[a.group])
        old = grp.get(a.field)
        new = None if a.value is None or a.value.lower() in ("null", "unknown") else a.value
        grp[a.field] = new
        sets = {f"{a.group}_json": jd(grp), "updated_at": now_utc()}
        if a.group == "plan":
            orig = dict(e["original_plan"])
            # Original pre-trade plan: only a still-empty field may be filled in, and only before the trade is open.
            if orig.get(a.field) is None and old is None and e["status"] in PRE_TRADE:
                orig[a.field] = new
                sets["original_plan_json"] = jd(orig)
        if a.group == "reflection":
            sets["reflection_recorded_at"] = now_utc()
        e2 = {**e, a.group: grp}
        sets["complete"], miss = _recompute_completeness(con, e2)
        sets["missing_fields"] = jd(miss)
        con.execute("UPDATE episodes SET " + ",".join(f"{k}=?" for k in sets) + " WHERE episode_id=?", (*sets.values(), a.episode_id))
        add_event(con, a.episode_id, "retrospective_amendment" if a.retrospective else "amendment",
                  f"{a.group}.{a.field}", old, new, a.source, a.reason)
    v = load_episode(connect(a.db), a.episode_id)
    out({"saved_and_verified": True, "episode_id": v["episode_id"], "field": f"{a.group}.{a.field}", "old_value": old,
         "new_value": v[a.group].get(a.field), "original_pre_trade_plan": v["original_plan"], "current_plan": v["plan"],
         "complete": bool(v["complete"]), "missing_critical_fields": v["missing_fields"]})

def cmd_resolve(a):
    con = connect(a.db)
    with Tx(con):
        r = con.execute("SELECT * FROM clarifications WHERE clarification_id=?", (a.clarification_id,)).fetchone()
        if not r:
            raise TMError("clarification not found")
        if a.value not in jl(r["candidates_json"]) and not a.allow_other:
            raise TMError(f"value not among candidates {jl(r['candidates_json'])}; pass --allow-other if the user gave a different value")
        con.execute("UPDATE clarifications SET status='confirmed_by_user', resolved_value_json=?, resolved_at=? WHERE clarification_id=?",
                    (jd(a.value), now_utc(), a.clarification_id))
        add_event(con, r["episode_id"], "clarification_resolved", r["field"], jl(r["candidates_json"]), a.value, a.source, a.reason)
    g, f = r["field"].split(".", 1)
    cmd_amend(argparse.Namespace(db=a.db, episode_id=r["episode_id"], group=g, field=f, value=a.value, source=a.source,
                                 reason=f"user confirmed clarification {a.clarification_id}", retrospective=False))

def cmd_set_status(a):
    con = connect(a.db)
    with Tx(con):
        e = load_episode(con, a.episode_id)
        if a.status in ("open", "partial") and not a.user_confirmed:
            nf = con.execute("SELECT COUNT(*) c FROM fills WHERE episode_id=? AND confirmed=1", (a.episode_id,)).fetchone()["c"]
            if nf == 0:
                raise TMError("refused: a trade is marked open only on explicit user confirmation (--user-confirmed) "
                              "or confirmed execution evidence (fills). An intention is not an execution.")
        if a.status == "closed":
            raise TMError("use 'close' so the outcome is computed from confirmed fills")
        con.execute("UPDATE episodes SET status=?, updated_at=? WHERE episode_id=?", (a.status, now_utc(), a.episode_id))
        add_event(con, a.episode_id, "status_change", "status", e["status"], a.status, a.source, a.reason)
    v = verify(a.db, "episodes", "episode_id=?", (a.episode_id,), "episode")
    out({"saved_and_verified": True, "episode_id": a.episode_id, "old_status": e["status"], "new_status": v["status"]})

def cmd_show(a):
    con = connect(a.db)
    e = load_episode(con, a.episode_id)
    for t, k in (("events", "event_id"), ("fills", "filled_at"), ("cash_flows", "cash_flow_id"), ("clarifications", "recorded_at"), ("evidence", "recorded_at")):
        e[t] = [dict(r) for r in con.execute(f"SELECT * FROM {t} WHERE episode_id=? ORDER BY {k}", (a.episode_id,))]
    out(e)

def cmd_list(a):
    con = connect(a.db)
    out([dict(r) for r in con.execute("SELECT episode_id,strategy_id,instrument,direction,status,holding_period,complete,is_paper,synthetic,created_at FROM episodes ORDER BY created_at")])

# ---------------------------------------------------------------- fills / import
def insert_fill(con, eid, side, qty, price, fee, ts, source, import_key=None, order_id=None, fee_currency=None, confirmed=1):
    if side not in ("buy", "sell"):
        raise TMError("side must be buy or sell")
    if D(qty) <= 0 or D(price) <= 0 or D(fee or 0) < 0:
        raise TMError("qty and price must be > 0, fee >= 0")
    fid = new_id("FIL")
    con.execute("""INSERT INTO fills(fill_id,episode_id,import_key,side,qty,price,fee,fee_currency,filled_at,order_id,confirmed,
        source,recorded_at,synthetic) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
        (fid, eid, import_key, side, str(D(qty)), str(D(price)), str(D(fee or 0)), fee_currency, norm_ts(ts), order_id,
         confirmed, source, now_utc(), synthetic_flag(con)))
    return fid

def confirmed_fills(con, eid):
    fills = con.execute("SELECT * FROM fills WHERE episode_id=? AND confirmed=1 ORDER BY filled_at, fill_id", (eid,)).fetchall()
    net = sum(((D(f["qty"]) if f["side"] == "buy" else -D(f["qty"])) for f in fills), Decimal(0))
    return fills, net

def refresh_status_from_fills(con, eid):
    e = load_episode(con, eid)
    fills, net = confirmed_fills(con, eid)
    if not fills or e["status"] == "closed":
        return e["status"]
    entry_side = "sell" if e["direction"] == "short" else "buy"
    has_exit = any(f["side"] != entry_side for f in fills)
    new = "partial" if (has_exit and net != 0) else ("open" if net != 0 else e["status"])
    if net == 0 and e["status"] not in ("open", "partial"):
        new = "partial"  # flat by fills but not yet closed via 'close'
    if new != e["status"]:
        con.execute("UPDATE episodes SET status=?, updated_at=? WHERE episode_id=?", (new, now_utc(), eid))
        add_event(con, eid, "status_change", "status", e["status"], new, "fills", "derived from confirmed fills")
    return new

def cmd_add_fill(a):
    con = connect(a.db)
    with Tx(con):
        load_episode(con, a.episode_id)
        if a.import_key and con.execute("SELECT 1 FROM fills WHERE import_key=?", (a.import_key,)).fetchone():
            dup = True
        else:
            dup = False
            fid = insert_fill(con, a.episode_id, a.side, a.qty, a.price, a.fee, a.time, a.source, a.import_key, a.order_id,
                              a.fee_currency, 0 if a.unconfirmed else 1)
            add_event(con, a.episode_id, "fill_added", "execution.fills", None,
                      {"fill_id": fid, "side": a.side, "qty": a.qty, "price": a.price, "fee": a.fee, "confirmed": not a.unconfirmed},
                      a.source, a.reason)
            st = refresh_status_from_fills(con, a.episode_id)
    if dup:
        out({"duplicate": True, "import_key": a.import_key, "message": "fill with this source key already stored; nothing added"})
        return
    v = verify(a.db, "fills", "fill_id=?", (fid,), "fill")
    out({"saved_and_verified": True, "fill_id": v["fill_id"], "episode_id": a.episode_id, "confirmed": bool(v["confirmed"]),
         "episode_status": st})

def cmd_add_cash_flow(a):
    con = connect(a.db)
    with Tx(con):
        load_episode(con, a.episode_id)
        cid = new_id("CF")
        con.execute("INSERT INTO cash_flows VALUES(?,?,?,?,?,?,?,?,?,?)",
                    (cid, a.episode_id, a.import_key, a.kind, str(D(a.amount)), a.currency, norm_ts(a.time), a.source, now_utc(), synthetic_flag(con)))
        add_event(con, a.episode_id, "cash_flow_added", "execution.cash_flows", None, {"id": cid, "kind": a.kind, "amount": a.amount}, a.source, a.reason)
    v = verify(a.db, "cash_flows", "cash_flow_id=?", (cid,), "cash flow")
    out({"saved_and_verified": True, "cash_flow_id": v["cash_flow_id"], "note": "signed: negative amount = cost paid, positive = received"})

IMPORT_COLS = ["source_id", "timestamp", "venue", "instrument", "market_type", "type", "status", "side", "qty", "price",
               "fee", "fee_currency", "amount", "currency", "order_id"]

def import_key_for(row):
    """Deterministic key: exchange trade/source id when present, else a hash of the normalised economic fields."""
    if row.get("source_id"):
        return "SRC:" + (row.get("venue") or "").lower() + ":" + row["source_id"].strip()
    basis = "|".join(str(row.get(c, "") or "").strip().lower() for c in
                     ["venue", "instrument", "timestamp", "type", "side", "qty", "price", "fee", "order_id", "amount"])
    return "H:" + hashlib.sha256(basis.encode()).hexdigest()[:32]

def classify(row):
    t = (row.get("type") or "").strip().lower()
    st = (row.get("status") or "").strip().lower()
    if st in ("cancelled", "canceled", "rejected", "expired") or t in ("cancel", "cancelled", "canceled"):
        return "cancelled"
    if t in ("fill", "trade", "execution") and st in ("", "filled", "partially_filled", "partial", "executed"):
        return "fill"
    if t in ("order", "limit", "market", "stop"):
        return "order"
    if t in ("funding", "funding_fee"):
        return "funding"
    if t in ("borrow", "interest"):
        return "borrow"
    if t in ("transfer", "deposit", "withdrawal"):
        return "transfer"
    return "unknown"

def cmd_import_fills(a):
    con = connect(a.db)
    raw = open(a.csv, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
    detected = list(rows[0].keys()) if rows else []
    report = {"source_file": os.path.abspath(a.csv), "source_sha256": sha, "source_file_modified": False, "rows_in_file": len(rows),
              "detected_columns": detected, "unrecognised_columns": [c for c in detected if c not in IMPORT_COLS],
              "imported": [], "duplicates": [], "excluded": [], "uncertain": [], "episodes_created": [], "episodes_updated": []}
    plan, seen = [], set()
    for i, row in enumerate(rows, start=2):
        row = {k: (v.strip() if isinstance(v, str) else v) for k, v in row.items()}
        key = import_key_for(row)
        rtype = classify(row)
        dup = key in seen or con.execute("SELECT 1 FROM import_rows WHERE import_key=?", (key,)).fetchone() is not None
        seen.add(key)
        reason = None
        if dup:
            disp = "duplicate"
        elif rtype == "fill":
            try:
                norm_ts(row["timestamp"])
                assert D(row["qty"]) > 0 and D(row["price"]) > 0 and D(row.get("fee") or 0) >= 0
                assert (row.get("side") or "").lower() in ("buy", "sell") and row.get("instrument")
                disp = "imported"
            except Exception as ex:
                disp, reason = "uncertain", f"unparseable fill: {ex!r}"
        elif rtype in ("funding", "borrow"):
            disp = "imported"
        elif rtype in ("order", "cancelled", "transfer"):
            disp, reason = "excluded", f"{rtype} row is not an executed trade"
        else:
            disp, reason = "uncertain", "row type not recognised; needs user review"
        plan.append((i, row, key, rtype, disp, reason))
        bucket = {"imported": "imported", "duplicate": "duplicates", "excluded": "excluded", "uncertain": "uncertain"}[disp]
        report[bucket].append({"row": i, "import_key": key, "type": rtype, **({"reason": reason} if reason else {})})
    new_f = [(r, k) for (_, r, k, t, d, _) in plan if t == "fill" and d == "imported"]
    all_f = [r for (_, r, k, t, d, _) in plan if t == "fill" and d in ("imported", "duplicate")]
    tot = lambda rs, side: fmt(sum((D(r["qty"]) for r in rs if r["side"].lower() == side), Decimal(0)))
    report["source_totals_all_fill_rows"] = {"qty_buy": tot(all_f, "buy"), "qty_sell": tot(all_f, "sell"),
                                             "fees": fmt(sum((D(r.get("fee") or 0) for r in all_f), Decimal(0)))}
    report["counts"] = {k: len(report[k]) for k in ("imported", "duplicates", "excluded", "uncertain")}
    if a.dry_run:
        report.update({"dry_run": True, "note": "Preview only; nothing written. Explain ambiguities before finalising."})
        out(report); return
    if not new_f and not [1 for p in plan if p[4] == "imported"]:
        report.update({"batch_id": None, "note": "no new rows; nothing written (idempotent retry)"})
        out(report); return
    batch = new_id("IMP")
    with Tx(con):
        con.execute("INSERT INTO import_batches VALUES(?,?,?,?,?,?)", (batch, os.path.abspath(a.csv), sha, now_utc(), None, synthetic_flag(con)))
        for i, row, key, rtype, disp, reason in plan:
            if disp != "duplicate":
                con.execute("INSERT INTO import_rows VALUES(?,?,?,?,?,?,?,?,?)",
                            (key, batch, i, rtype, disp, reason, jd(row), now_utc(), synthetic_flag(con)))
        # Reconcile fills into trades per (venue, instrument): a trade runs flat -> non-flat -> flat.
        fills_new = sorted([(norm_ts(r["timestamp"]), r, k) for r, k in new_f], key=lambda x: (x[0], x[2]))
        by_inst = {}
        for ts, r, k in fills_new:
            by_inst.setdefault(((r.get("venue") or "").lower(), r["instrument"].upper()), []).append((ts, r, k))
        for (venue, inst), fl in by_inst.items():
            cur = con.execute("""SELECT episode_id FROM episodes WHERE upper(instrument)=? AND lower(coalesce(venue,''))=?
                AND status IN ('open','partial') AND source LIKE 'import:%' ORDER BY created_at DESC LIMIT 1""", (inst, venue)).fetchone()
            eid = cur["episode_id"] if cur else None
            net = confirmed_fills(con, eid)[1] if eid else Decimal(0)
            for ts, r, k in fl:
                side = r["side"].lower()
                if eid is None:
                    eid = "EP-IMP-" + hashlib.sha256(k.encode()).hexdigest()[:12].upper()
                    ctx = {"instrument": inst, "venue": venue or None, "market_type": r.get("market_type") or None,
                           "timezone": "UTC (normalised on import)"}
                    con.execute("""INSERT INTO episodes(episode_id,instrument,venue,market_type,direction,status,holding_period,
                        retrospective,context_json,thesis_json,plan_json,original_plan_json,decision_json,execution_json,outcome_json,
                        reflection_json,complete,missing_fields,decision_time,created_at,updated_at,source,synthetic)
                        VALUES(?,?,?,?,?,'open','unknown',1,?,?,?,?,?,?,?,?,0,?,?,?,?,?,?)""",
                        (eid, inst, venue or None, r.get("market_type") or "unknown", "long" if side == "buy" else "short", jd(ctx),
                         jd({"note": "unknown: execution history does not reveal the original thesis"}), jd({}), jd({}), jd({}),
                         jd({}), jd({}), jd({}),
                         jd(["thesis.trigger", "plan.invalidation", "plan.risk_basis", "context.holding_period",
                             "original stop unknown => R unknown"]), ts, now_utc(), now_utc(), f"import:{batch}", synthetic_flag(con)))
                    add_event(con, eid, "created", None, None, {"from_import": batch}, f"import:{batch}", "reconstructed from fills; thesis not inferred")
                    report["episodes_created"].append(eid)
                elif eid not in report["episodes_created"] and eid not in report["episodes_updated"]:
                    report["episodes_updated"].append(eid)
                fid = insert_fill(con, eid, side, r["qty"], r["price"], r.get("fee") or "0", r["timestamp"], f"import:{batch}", k,
                                  r.get("order_id"), r.get("fee_currency"))
                add_event(con, eid, "fill_added", "execution.fills", None, {"fill_id": fid, "import_key": k}, f"import:{batch}", "history import")
                net += D(r["qty"]) if side == "buy" else -D(r["qty"])
                refresh_status_from_fills(con, eid)
                if net == 0:
                    report.setdefault("flat_after_import_ready_to_close", []).append(eid)
                    eid = None
        for i, row, key, rtype, disp, reason in plan:
            if rtype in ("funding", "borrow") and disp == "imported":
                con.execute("INSERT INTO cash_flows VALUES(?,?,?,?,?,?,?,?,?,?)",
                            (new_id("CF"), None, key, rtype, str(D(row.get("amount") or row.get("fee") or 0)), row.get("currency"),
                             norm_ts(row.get("timestamp")), f"import:{batch}", now_utc(), synthetic_flag(con)))
        report["note_funding"] = "funding/borrow rows stored as unattributed cash_flows; attribute to an episode after asking about netting"
        report["source_sha256_after"] = hashlib.sha256(open(a.csv, "rb").read()).hexdigest()
        report["source_file_modified"] = report["source_sha256_after"] != sha
        con.execute("UPDATE import_batches SET report_json=? WHERE batch_id=?", (jd(report), batch))
    v = verify(a.db, "import_batches", "batch_id=?", (batch,), "import batch")
    report.update({"batch_id": v["batch_id"], "saved_and_verified": True})
    out(report)

# ---------------------------------------------------------------- outcome / P&L
def compute_pnl(con, e):
    fills, net = confirmed_fills(con, e["episode_id"])
    res = {"convention": R_CONVENTION, "label": "position P&L in quote currency - NOT account or portfolio return",
           "quote_currency": e.get("quote_currency"), "warnings": []}
    if not fills:
        res.update({"state": "no_confirmed_fills", "gross_realised_pnl": None, "net_realised_pnl": None, "r_multiple_net": None})
        return res
    mtype = (e.get("market_type") or "unknown").lower()
    if mtype.startswith("inverse") or mtype == "option":
        res.update({"state": "unsupported_mechanics", "gross_realised_pnl": None, "net_realised_pnl": None, "r_multiple_net": None})
        res["warnings"].append("inverse/nonlinear product: linear P&L formula not applied; supply contract mechanics")
        return res
    m_raw = e["plan"].get("multiplier") or e["original_plan"].get("multiplier")
    mult = D(m_raw or 1)
    if mtype in ("perpetual", "future", "unknown", "other") and not m_raw:
        res["warnings"].append(f"market_type '{mtype}': contract multiplier not confirmed; linear multiplier 1 assumed")
    direction = e["direction"] if e["direction"] in ("long", "short") else ("long" if fills[0]["side"] == "buy" else "short")
    entry_side = "buy" if direction == "long" else "sell"
    ent = [f for f in fills if f["side"] == entry_side]
    ext = [f for f in fills if f["side"] != entry_side]
    q_in = sum((D(f["qty"]) for f in ent), Decimal(0))
    q_out = sum((D(f["qty"]) for f in ext), Decimal(0))
    avg_in = sum((D(f["qty"]) * D(f["price"]) for f in ent), Decimal(0)) / q_in if q_in else None
    avg_out = sum((D(f["qty"]) * D(f["price"]) for f in ext), Decimal(0)) / q_out if q_out else None
    fees = sum((D(f["fee"]) for f in fills), Decimal(0))
    cfs = con.execute("SELECT kind, amount FROM cash_flows WHERE episode_id=?", (e["episode_id"],)).fetchall()
    other = sum((D(c["amount"]) for c in cfs), Decimal(0))  # signed: negative = cost
    sign = Decimal(1) if direction == "long" else Decimal(-1)
    closed_q = min(q_in, q_out)
    if q_out > q_in:
        res["warnings"].append("exit quantity exceeds entry quantity - check netting / missing entry fills")
    gross = (avg_out - avg_in) * closed_q * sign * mult if (closed_q and avg_out is not None and avg_in is not None) else Decimal(0)
    net_pnl = gross - fees + other
    op = e["original_plan"]
    stop = D(op.get("stop") or op.get("protective_stop") or op.get("invalidation_price"))
    risk = abs(avg_in - stop) * q_in * mult if (stop is not None and avg_in is not None) else None
    if risk is not None and risk == 0:
        risk = None
        res["warnings"].append("initial risk computed as zero; R undefined")
    if len(ent) > 1:
        res["warnings"].append("scale-in: initial risk uses total entered quantity at weighted entry vs original stop; confirm basis")
    state = "closed" if (net == 0 and q_in > 0) else ("partial" if closed_q > 0 else "open")
    res.update({
        "state": state, "direction": direction, "entered_qty": fmt(q_in), "exited_qty": fmt(q_out),
        "remaining_qty": fmt(abs(net)), "weighted_entry": fmt(avg_in), "weighted_exit": fmt(avg_out), "multiplier": fmt(mult),
        "gross_realised_pnl": fmt(gross), "fees": fmt(fees), "funding_borrow_other": fmt(other),
        "net_realised_pnl": fmt(net_pnl), "unrealised_pnl": "0" if net == 0 else None,
        "original_stop_used": fmt(stop), "current_stop_not_used": e["plan"].get("stop"), "initial_risk": fmt(risk),
        "r_multiple_gross": fmt(gross / risk) if (risk and state == "closed") else None,
        "r_multiple_net": fmt(net_pnl / risk) if (risk and state == "closed") else None,
        "win_loss": None if state != "closed" else ("win" if net_pnl > 0 else "loss" if net_pnl < 0 else "breakeven"),
        "holding_time_hours": (fmt(Decimal((parse_ts(ext[-1]["filled_at"]) - parse_ts(ent[0]["filled_at"])).total_seconds()) / 3600)
                               if (ext and ent and state == "closed") else None),
        "fills_used": [f["fill_id"] for f in fills], "data_complete": risk is not None})
    if risk is None:
        res["r_note"] = "R unknown: no valid initial risk basis (no original pre-trade stop recorded)"
    if net != 0:
        res["unrealised_note"] = "unrealised P&L unknown: no confirmed mark stored; price touches are not fills"
    return res

def cmd_close(a):
    con = connect(a.db)
    with Tx(con):
        e = load_episode(con, a.episode_id)
        pnl = compute_pnl(con, e)
        if pnl["state"] != "closed":
            raise TMError(f"cannot close: confirmed fills show state '{pnl['state']}' (remaining qty {pnl.get('remaining_qty')}). "
                          "Record the actual exit fill first; a target touch in a price feed is not a fill.")
        ts = now_utc()
        con.execute("UPDATE episodes SET status='closed', outcome_json=?, outcome_recorded_at=?, closed_at=?, updated_at=? WHERE episode_id=?",
                    (jd(pnl), ts, ts, ts, a.episode_id))
        add_event(con, a.episode_id, "closed", "outcome", e["outcome"] or None, pnl, a.source, a.reason or "closed from confirmed fills")
    v = load_episode(connect(a.db), a.episode_id)
    out({"saved_and_verified": True, "episode_id": v["episode_id"], "status": v["status"], "outcome": v["outcome"]})

def cmd_pnl(a):
    con = connect(a.db)
    out(compute_pnl(con, load_episode(con, a.episode_id)))

def cmd_observe_price(a):
    """Record a price observation (e.g. target touched in a feed). Never creates a fill or realised P&L."""
    con = connect(a.db)
    with Tx(con):
        e = load_episode(con, a.episode_id)
        add_event(con, a.episode_id, "price_observation", "context.price_observed", None,
                  {"price": a.price, "observed_at": norm_ts(a.time), "feed": a.feed, "note": a.note}, a.source,
                  "price observation only - not an execution")
    c2 = connect(a.db)
    e2 = load_episode(c2, a.episode_id)
    pnl = compute_pnl(c2, e2)
    out({"saved_and_verified": True, "episode_id": a.episode_id, "status_before": e["status"], "status_after": e2["status"],
         "realised_pnl": pnl.get("net_realised_pnl") if pnl["state"] in ("closed", "partial") else None,
         "pnl_state": pnl["state"], "remaining_qty": pnl.get("remaining_qty"), "outcome_stored": e2["outcome"] or None,
         "note": "Target touch recorded as an observation only. No fill, no realised profit."})

# ---------------------------------------------------------------- reflection
REFLECT_FIELDS = ["decision_quality", "rule_adherence", "execution_quality", "alternative_explanations", "provisional_lesson",
                  "user_correction", "notes"]

def cmd_reflect(a):
    con = connect(a.db)
    with Tx(con):
        e = load_episode(con, a.episode_id)
        old = e["reflection"]
        new = dict(old)
        for k in REFLECT_FIELDS:
            if getattr(a, k) is not None:
                new[k] = getattr(a, k)
        new["process_quality"] = {k: new.get(k) for k in ("decision_quality", "rule_adherence", "execution_quality")}
        new["outcome_quality"] = (e["outcome"] or {}).get("win_loss")
        new["separation_note"] = "process judged on information available at decision time; independent of outcome"
        ts = now_utc()
        con.execute("UPDATE episodes SET reflection_json=?, reflection_recorded_at=?, updated_at=? WHERE episode_id=?", (jd(new), ts, ts, a.episode_id))
        add_event(con, a.episode_id, "reflection", "reflection", old, new, a.source, a.reason)
    v = load_episode(connect(a.db), a.episode_id)
    out({"saved_and_verified": True, "episode_id": v["episode_id"], "status": v["status"],
         "outcome_unchanged": {k: v["outcome"].get(k) for k in ("win_loss", "net_realised_pnl", "r_multiple_net")},
         "process_quality": v["reflection"]["process_quality"], "outcome_quality": v["reflection"]["outcome_quality"]})

# ---------------------------------------------------------------- evidence
def evidence_view(r, holding, as_of):
    ref = r["data_as_of"] or r["published_at"]
    age = (parse_ts(as_of) - parse_ts(ref)).total_seconds() if ref else None
    limit = FRESHNESS.get(holding or "unknown", FRESHNESS["unknown"])
    stale = True if age is None else age > limit
    d = dict(r)
    d.update({"assessed_as_of": as_of, "holding_period_basis": holding or "unknown",
              "age_hours": None if age is None else round(age / 3600, 2), "freshness_limit_hours": limit / 3600, "stale": stale,
              "usable_as_current_fact": (not stale) and r["verification_status"] == "verified" and not r["is_rumour"],
              "label": ("STALE" if stale else "FRESH") + " / " + r["verification_status"].upper() + (" / RUMOUR" if r["is_rumour"] else "")})
    return d

def cmd_add_evidence(a):
    con = connect(a.db)
    if a.verification not in ("verified", "unverified", "contradicted"):
        raise TMError("verification must be verified|unverified|contradicted")
    with Tx(con):
        if a.episode_id:
            load_episode(con, a.episode_id)
        eid = new_id("EVD")
        con.execute("INSERT INTO evidence VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    (eid, a.episode_id, a.url, a.file_ref, norm_ts(a.published_at), norm_ts(a.data_as_of),
                     norm_ts(a.retrieved_at) or now_utc(), a.finding, a.reliability, a.claim, a.verification, 1 if a.rumour else 0,
                     a.date_kind, now_utc(), synthetic_flag(con)))
        if a.episode_id:
            add_event(con, a.episode_id, "evidence_linked", "evidence", None, eid, a.source, "evidence saved with decision")
    v = verify(a.db, "evidence", "evidence_id=?", (eid,), "evidence")
    hp = a.holding_period
    if not hp and a.episode_id:
        hp = connect(a.db).execute("SELECT holding_period FROM episodes WHERE episode_id=?", (a.episode_id,)).fetchone()["holding_period"]
    out({"saved_and_verified": True, "evidence_id": eid, "evidence": evidence_view(v, hp, norm_ts(a.as_of) or now_utc())})

def cmd_evidence_status(a):
    con = connect(a.db)
    r = con.execute("SELECT * FROM evidence WHERE evidence_id=?", (a.evidence_id,)).fetchone()
    if not r:
        raise TMError("evidence not found")
    hp = a.holding_period
    if not hp and r["episode_id"]:
        hp = con.execute("SELECT holding_period FROM episodes WHERE episode_id=?", (r["episode_id"],)).fetchone()["holding_period"]
    out(evidence_view(r, hp, norm_ts(a.as_of) or now_utc()))

# ---------------------------------------------------------------- lessons & reviews
def cmd_add_lesson(a):
    con = connect(a.db)
    if a.status not in LESSON_STATUS:
        raise TMError(f"status must be one of {LESSON_STATUS}")
    sup = [x.strip() for x in (a.supporting or "").split(",") if x.strip()]
    contra = [x.strip() for x in (a.contradicting or "").split(",") if x.strip()]
    scope = json.loads(a.scope) if a.scope else {}
    if len(scope.get("strategies", [])) > 1 and not a.cross_strategy_justification:
        raise TMError("a lesson spanning several strategies needs --cross-strategy-justification explaining its relevance")
    n = len(set(sup + contra))
    if n <= 1 and a.status in ("provisional_pattern", "prospectively_supported"):
        raise TMError("a single episode supports only a 'hypothesis', not a pattern or rule")
    with Tx(con):
        for x in sup + contra:
            load_episode(con, x)
        if a.lesson_id:
            lid = a.lesson_id
            prev = con.execute("SELECT MAX(version) m FROM lessons WHERE lesson_id=?", (lid,)).fetchone()["m"]
            if prev is None:
                raise TMError("lesson to revise not found")
        else:
            lid, prev = new_id("LSN"), 0
        ver = prev + 1
        con.execute("INSERT INTO lessons VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    (lid, ver, a.proposition, jd(scope), jd(sup), jd(contra), n, a.status, a.uncertainty, a.test_plan,
                     a.limitations, a.cross_strategy_justification, a.review_date, a.reason, now_utc(), synthetic_flag(con)))
    v = verify(a.db, "lessons", "lesson_id=? AND version=?", (lid, ver), "lesson")
    out({"saved_and_verified": True, "lesson_id": lid, "version": ver, "status": v["status"], "sample_size": v["sample_size"],
         "supporting": sup, "contradicting": contra, "prior_versions_retained": prev, "recorded_at": v["recorded_at"]})

def cmd_add_review(a):
    con = connect(a.db)
    with Tx(con):
        rid = new_id("REV")
        con.execute("INSERT INTO reviews VALUES(?,?,?,?,?,?,?,?,?)",
                    (rid, a.scope, a.included, a.exclusions, a.calculations, a.findings, a.proposed_changes, now_utc(), synthetic_flag(con)))
    v = verify(a.db, "reviews", "review_id=?", (rid,), "review")
    out({"saved_and_verified": True, "review_id": v["review_id"]})

# ---------------------------------------------------------------- retrieval
CRITERIA = ["strategy_id", "holding_period", "instrument_class", "direction", "regime", "catalyst_type", "market_type", "instrument"]
COMPARE = ["regime", "catalyst_type", "instrument", "market_type", "direction", "instrument_class"]

def cmd_retrieve(a):
    con = connect(a.db)
    as_of = norm_ts(a.as_of) or now_utc()
    filters = {c: getattr(a, c) for c in CRITERIA if getattr(a, c, None)}
    rows = [dict(r) for r in con.execute("SELECT * FROM episodes")]
    excl = {"recorded_after_as_of": 0, "not_completed_as_of": 0, "paper_excluded": 0, "criteria_mismatch": 0}
    eligible, context_open = [], []
    for r in rows:
        if (r["decision_time"] or "") > as_of or r["created_at"] > as_of:
            excl["recorded_after_as_of"] += 1; continue
        mism = [c for c, v in filters.items() if (r.get(c) or "").lower() != v.lower()]
        completed = r["status"] == "closed" and r["outcome_recorded_at"] and r["outcome_recorded_at"] <= as_of
        if not completed:
            if not mism and r["status"] in ("open", "partial"):
                context_open.append({"episode_id": r["episode_id"], "status": r["status"], "use": "exposure/context only - not an outcome"})
            excl["not_completed_as_of"] += 1; continue
        if r["is_paper"] and not a.include_paper:
            excl["paper_excluded"] += 1; continue
        if mism:
            excl["criteria_mismatch"] += 1; continue
        oc = jl(r["outcome_json"], {})
        refl = jl(r["reflection_json"], {}) if (r["reflection_recorded_at"] or "") <= as_of else {"withheld": "reflection recorded after as_of"}
        eligible.append({"episode_id": r["episode_id"], "strategy_id": r["strategy_id"], "instrument": r["instrument"],
                         "instrument_class": r["instrument_class"], "direction": r["direction"], "holding_period": r["holding_period"],
                         "regime": r["regime"], "catalyst_type": r["catalyst_type"], "market_type": r["market_type"],
                         "decision_time": r["decision_time"], "win_loss": oc.get("win_loss"), "net_realised_pnl": oc.get("net_realised_pnl"),
                         "r_multiple_net": oc.get("r_multiple_net"), "outcome_recorded_at": r["outcome_recorded_at"],
                         "reflection": refl, "is_paper": bool(r["is_paper"]), "synthetic": bool(r["synthetic"])})
    eligible.sort(key=lambda x: x["decision_time"] or "", reverse=True)
    sel = eligible[:a.limit]
    for k in ("loss", "win", "breakeven"):  # never let the sample masquerade as one-sided
        if k in {x["win_loss"] for x in eligible} and k not in {x["win_loss"] for x in sel}:
            cand = next(x for x in eligible if x["win_loss"] == k)
            if len(sel) >= a.limit:
                sel[-1] = cand
            else:
                sel.append(cand)
    probe = {c: getattr(a, "compare_" + c, None) for c in COMPARE}
    for x in sel:
        x["matched_on"] = sorted(filters.keys())
        x["differences"] = {c: {"query": v, "case": x.get(c)} for c, v in probe.items() if v and (x.get(c) or "").lower() != v.lower()}
        x["unknown_attributes"] = [c for c in ("regime", "catalyst_type", "instrument_class") if not x.get(c)]
    latest = {}
    for l in con.execute("SELECT * FROM lessons WHERE recorded_at<=? ORDER BY lesson_id, version", (as_of,)):
        latest[l["lesson_id"]] = dict(l)  # latest version recorded on/before as_of
    later = con.execute("SELECT COUNT(*) FROM lessons WHERE recorded_at>?", (as_of,)).fetchone()[0]
    wl = [x["win_loss"] for x in eligible]
    out({"as_of": as_of, "criteria": filters, "method": "transparent structured filters; no embeddings, no similarity scores",
         "total_episodes_in_store": len(rows), "eligible_cohort_size": len(eligible),
         "cohort_outcomes": {"win": wl.count("win"), "loss": wl.count("loss"), "breakeven": wl.count("breakeven")},
         "returned": len(sel), "cases": sel, "exclusions": excl, "open_context_only": context_open,
         "lessons_as_of": [{"lesson_id": l["lesson_id"], "version": l["version"], "proposition": l["proposition"],
                            "status": l["status"], "sample_size": l["sample_size"], "recorded_at": l["recorded_at"],
                            "supporting": jl(l["supporting_ids_json"]), "contradicting": jl(l["contradicting_ids_json"])} for l in latest.values()],
         "lesson_versions_excluded_as_recorded_after_as_of": later,
         "no_history": len(eligible) == 0,
         "message": ("No suitable completed history for these criteria; proceed without personal-history claims."
                     if not eligible else f"{len(sel)} of {len(eligible)} eligible completed episodes shown; contrary outcomes included where present.")})

# ---------------------------------------------------------------- cohort summary
def cmd_summary(a):
    con = connect(a.db)
    groups = {}
    for r in (dict(x) for x in con.execute("SELECT * FROM episodes")):
        if a.strategy_id and r["strategy_id"] != a.strategy_id:
            continue
        cat = "paper" if r["is_paper"] else ("real_closed" if r["status"] == "closed" else
              "skipped_rejected_deferred" if r["status"] in ("rejected", "deferred") else "not_closed")
        groups.setdefault((r["strategy_id"] or "(unassigned)", r["holding_period"] or "unknown", cat), []).append(r)
    res = []
    for (sid, hp, cat), eps in sorted(groups.items()):
        g = {"strategy_id": sid, "holding_period": hp, "cohort": cat, "total_records": len(eps)}
        if cat in ("real_closed", "paper"):
            closed = [e for e in eps if e["status"] == "closed"]
            oc = [jl(e["outcome_json"], {}) for e in closed]
            valid = [o for o in oc if o.get("net_realised_pnl") is not None]
            ccy = {e["quote_currency"] for e in closed}
            nets = [D(o["net_realised_pnl"]) for o in valid]
            wins = [x for x in nets if x > 0]; losses = [x for x in nets if x < 0]
            rs = [D(o["r_multiple_net"]) for o in valid if o.get("r_multiple_net") is not None]
            g.update({"closed_with_valid_pnl": len(valid), "excluded_no_pnl": len(closed) - len(valid),
                      "quote_currencies": sorted(c or "unknown" for c in ccy),
                      "net_pnl_sum": fmt(sum(nets, Decimal(0))) if len(ccy) <= 1 else "not summed: mixed currencies",
                      "wins": len(wins), "losses": len(losses), "breakeven": len(nets) - len(wins) - len(losses),
                      "avg_win": fmt(sum(wins, Decimal(0)) / len(wins)) if wins else None,
                      "avg_loss": fmt(sum(losses, Decimal(0)) / len(losses)) if losses else None,
                      "expectancy_per_trade": fmt(sum(nets, Decimal(0)) / len(nets)) if nets else None,
                      "expectancy_denominator": f"{len(nets)} closed trades with valid net P&L",
                      "r_trades": len(rs), "avg_r_net": fmt(sum(rs, Decimal(0)) / len(rs)) if rs else None,
                      "r_denominator": f"{len(rs)} trades with a valid original-stop risk basis",
                      "drawdown": "not reported: no adequate ordered equity series",
                      "episode_ids": [e["episode_id"] for e in closed]})
        else:
            g["episode_ids"] = [e["episode_id"] for e in eps]
        res.append(g)
    out({"cohorts": res, "note": "Separated by strategy, holding period and real/paper/skipped. Position P&L, not account return. "
                                 "Sample sizes shown before any conclusion; small samples are anecdotes."})

# ---------------------------------------------------------------- export / backup / delete
def cmd_export(a):
    con = connect(a.db)
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    d = os.path.join(a.out_dir, f"export-{stamp}")
    os.makedirs(d, exist_ok=False)
    data = {t: [dict(r) for r in con.execute(f"SELECT * FROM {t}")] for t in TABLES}
    tmp = os.path.join(d, "journal.json.tmp")
    with open(tmp, "w") as f:
        json.dump({"exported_at": now_utc(), "db": os.path.abspath(a.db), "schema_version": SCHEMA_VERSION, "tables": data}, f, indent=1, default=str)
    os.replace(tmp, os.path.join(d, "journal.json"))
    for t in TABLES:
        with open(os.path.join(d, f"{t}.csv"), "w", newline="") as f:
            cols = [c[1] for c in con.execute(f"PRAGMA table_info({t})")]
            w = csv.writer(f); w.writerow(cols)
            for r in data[t]:
                w.writerow([r[c] for c in cols])
    md = [f"# Trading Memory export {stamp}", "", f"Store: `{os.path.abspath(a.db)}` (kind: {store_kind(con)})", "",
          "## Record counts", ""] + [f"- {k}: {v}" for k, v in record_counts(con).items()] + ["", "## Episodes", ""]
    for e in data["episodes"]:
        oc = jl(e["outcome_json"], {})
        md.append(f"- **{e['episode_id']}** {e['instrument'] or '?'} {e['direction'] or '?'} | {e['status']} | "
                  f"{e['strategy_id'] or 'no strategy'} / {e['holding_period']} | complete={bool(e['complete'])} | "
                  f"net={oc.get('net_realised_pnl')} R={oc.get('r_multiple_net')}" + (" | SYNTHETIC" if e["synthetic"] else ""))
    md += ["", "## Lessons", ""] + [f"- {l['lesson_id']} v{l['version']} [{l['status']}] n={l['sample_size']}: {l['proposition']}" for l in data["lessons"]]
    md += ["", "P&L figures are position results in quote currency, not account return."]
    with open(os.path.join(d, "summary.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    reread = json.load(open(os.path.join(d, "journal.json")))["tables"]
    ok = all(len(reread[t]) == len(data[t]) for t in TABLES)
    out({"exported_and_verified": ok, "export_dir": os.path.abspath(d), "files": sorted(os.listdir(d))})

def cmd_backup(a):
    con = connect(a.db)
    os.makedirs(a.out_dir, exist_ok=True)
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    dst = os.path.join(a.out_dir, f"{os.path.splitext(os.path.basename(a.db))[0]}-{stamp}.db")
    b = sqlite3.connect(dst)
    con.backup(b); b.close()
    chk = sqlite3.connect(dst)
    integ = chk.execute("PRAGMA integrity_check").fetchone()[0]
    n = chk.execute("SELECT COUNT(*) FROM episodes").fetchone()[0]
    chk.close()
    out({"backup_verified": integ == "ok", "backup_path": os.path.abspath(dst), "integrity": integ, "episodes_in_backup": n})

def cmd_delete(a):
    con = connect(a.db)
    if a.all:
        if a.confirm != "DELETE ALL MY TRADING MEMORY DATA":
            raise TMError("to delete everything pass --confirm 'DELETE ALL MY TRADING MEMORY DATA'")
    elif not a.episode_id:
        raise TMError("specify --episode-id ID or --all")
    counts = {}
    with Tx(con):
        con.execute("UPDATE meta SET value='1' WHERE key='delete_authorised'")
        if a.all:
            for t in TABLES:
                if t not in ("schema_version", "meta"):
                    counts[t] = con.execute(f"DELETE FROM {t}").rowcount
        else:
            load_episode(con, a.episode_id)
            for t in ("events", "fills", "cash_flows", "clarifications", "evidence"):
                counts[t] = con.execute(f"DELETE FROM {t} WHERE episode_id=?", (a.episode_id,)).rowcount
            counts["episodes"] = con.execute("DELETE FROM episodes WHERE episode_id=?", (a.episode_id,)).rowcount
            refs = con.execute("SELECT lesson_id, version FROM lessons WHERE supporting_ids_json LIKE ? OR contradicting_ids_json LIKE ?",
                               (f'%"{a.episode_id}"%', f'%"{a.episode_id}"%')).fetchall()
            counts["lessons_still_referencing_deleted_id"] = [f"{r[0]} v{r[1]}" for r in refs]
        con.execute("UPDATE meta SET value='0' WHERE key='delete_authorised'")
    gone = True if a.all else connect(a.db).execute("SELECT 1 FROM episodes WHERE episode_id=?", (a.episode_id,)).fetchone() is None
    out({"deleted_and_verified": gone, "scope": "all" if a.all else a.episode_id, "rows_deleted": counts,
         "note": "Local files in backups/ and exports/ are NOT removed by this command; provider-side backups cannot be controlled."})

# ---------------------------------------------------------------- CLI
def build_parser():
    p = argparse.ArgumentParser(prog="tm.py", description=f"Trading Memory structured journal v{TM_VERSION} (never executes orders).")
    p.add_argument("--db", default=None, help="store path; default: TM_DB, else $TM_HOME/journal.db (TM_HOME default "
                   + DEFAULT_TM_HOME + ")")
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("version").set_defaults(f=cmd_version)
    s.add_parser("check-compat").set_defaults(f=cmd_check_compat)
    x = s.add_parser("init"); x.add_argument("--kind", choices=["personal", "synthetic_test"], default="personal"); x.set_defaults(f=cmd_init)
    s.add_parser("status").set_defaults(f=cmd_status)
    s.add_parser("print-schema").set_defaults(f=cmd_print_schema)
    x = s.add_parser("set-profile"); x.add_argument("key"); x.add_argument("value"); x.add_argument("--source", default="user"); x.add_argument("--reason"); x.set_defaults(f=cmd_set_profile)
    s.add_parser("show-profile").set_defaults(f=cmd_show_profile)
    x = s.add_parser("add-strategy")
    for o in ["strategy-id", "name", "asset-universe", "holding-period", "setup", "entry-rules", "exit-rules", "exclusions",
              "risk-rules", "abstain", "effective-from", "reason"]:
        x.add_argument("--" + o, required=(o == "name"))
    x.add_argument("--user-approved", action="store_true"); x.add_argument("--validated-evidence", action="store_true"); x.set_defaults(f=cmd_add_strategy)
    x = s.add_parser("show-strategy"); x.add_argument("strategy_id"); x.set_defaults(f=cmd_show_strategy)
    s.add_parser("list-strategies").set_defaults(f=cmd_list_strategies)
    x = s.add_parser("capture")
    x.add_argument("--text", help="verbatim user input / transcript"); x.add_argument("--episode-id")
    for o in ["strategy-id", "instrument", "instrument-class", "venue", "quote-currency", "regime", "catalyst-type", "decision-time"]:
        x.add_argument("--" + o)
    x.add_argument("--strategy-version", type=int); x.add_argument("--market-type", choices=MARKET_TYPES)
    x.add_argument("--direction", choices=DIRECTIONS, default="unknown"); x.add_argument("--holding-period", choices=HOLDING)
    x.add_argument("--status", choices=STATUSES, default="draft"); x.add_argument("--paper", action="store_true")
    x.add_argument("--retrospective", action="store_true"); x.add_argument("--source", default="user_message")
    for g in GROUPS:
        x.add_argument("--" + g, action="append", metavar="key=value")
    x.add_argument("--ambiguous", action="append", metavar="group.field=cand1|cand2")
    x.set_defaults(f=cmd_capture)
    x = s.add_parser("amend"); x.add_argument("episode_id"); x.add_argument("--group", required=True, choices=GROUPS); x.add_argument("--field", required=True)
    x.add_argument("--value", required=True); x.add_argument("--reason", required=True); x.add_argument("--source", default="user_message")
    x.add_argument("--retrospective", action="store_true"); x.set_defaults(f=cmd_amend)
    x = s.add_parser("resolve"); x.add_argument("clarification_id"); x.add_argument("--value", required=True); x.add_argument("--allow-other", action="store_true")
    x.add_argument("--source", default="user_message"); x.add_argument("--reason", default="user clarified"); x.set_defaults(f=cmd_resolve)
    x = s.add_parser("set-status"); x.add_argument("episode_id"); x.add_argument("status", choices=STATUSES); x.add_argument("--user-confirmed", action="store_true")
    x.add_argument("--reason", required=True); x.add_argument("--source", default="user_message"); x.set_defaults(f=cmd_set_status)
    x = s.add_parser("show"); x.add_argument("episode_id"); x.set_defaults(f=cmd_show)
    s.add_parser("list").set_defaults(f=cmd_list)
    x = s.add_parser("add-fill"); x.add_argument("episode_id"); x.add_argument("--side", required=True, choices=["buy", "sell"])
    x.add_argument("--qty", required=True); x.add_argument("--price", required=True); x.add_argument("--fee", default="0"); x.add_argument("--fee-currency")
    x.add_argument("--time", required=True); x.add_argument("--order-id"); x.add_argument("--import-key"); x.add_argument("--unconfirmed", action="store_true")
    x.add_argument("--source", default="user_confirmed"); x.add_argument("--reason", default="user reported fill"); x.set_defaults(f=cmd_add_fill)
    x = s.add_parser("add-cash-flow"); x.add_argument("episode_id"); x.add_argument("--kind", required=True, choices=["funding", "borrow", "other_fee", "rebate"])
    x.add_argument("--amount", required=True); x.add_argument("--currency"); x.add_argument("--time"); x.add_argument("--import-key")
    x.add_argument("--source", default="user_confirmed"); x.add_argument("--reason", default="cost reported"); x.set_defaults(f=cmd_add_cash_flow)
    x = s.add_parser("import-fills"); x.add_argument("csv"); x.add_argument("--dry-run", action="store_true"); x.set_defaults(f=cmd_import_fills)
    x = s.add_parser("close"); x.add_argument("episode_id"); x.add_argument("--reason"); x.add_argument("--source", default="user_confirmed"); x.set_defaults(f=cmd_close)
    x = s.add_parser("pnl"); x.add_argument("episode_id"); x.set_defaults(f=cmd_pnl)
    x = s.add_parser("observe-price"); x.add_argument("episode_id"); x.add_argument("--price", required=True); x.add_argument("--time", required=True)
    x.add_argument("--feed"); x.add_argument("--note"); x.add_argument("--source", default="price_feed"); x.set_defaults(f=cmd_observe_price)
    x = s.add_parser("reflect"); x.add_argument("episode_id")
    for o in REFLECT_FIELDS:
        x.add_argument("--" + o.replace("_", "-"))
    x.add_argument("--reason", default="post-trade review"); x.add_argument("--source", default="user_message"); x.set_defaults(f=cmd_reflect)
    x = s.add_parser("add-evidence"); x.add_argument("--episode-id"); x.add_argument("--url"); x.add_argument("--file-ref"); x.add_argument("--published-at")
    x.add_argument("--data-as-of"); x.add_argument("--retrieved-at"); x.add_argument("--finding", required=True); x.add_argument("--reliability")
    x.add_argument("--claim"); x.add_argument("--verification", default="unverified"); x.add_argument("--rumour", action="store_true")
    x.add_argument("--date-kind", choices=["scheduled_official", "estimate", "rumoured", "past_event", "unknown"])
    x.add_argument("--holding-period", choices=HOLDING); x.add_argument("--as-of"); x.add_argument("--source", default="research"); x.set_defaults(f=cmd_add_evidence)
    x = s.add_parser("evidence-status"); x.add_argument("evidence_id"); x.add_argument("--as-of"); x.add_argument("--holding-period", choices=HOLDING); x.set_defaults(f=cmd_evidence_status)
    x = s.add_parser("add-lesson"); x.add_argument("--lesson-id", help="revise an existing lesson (adds a new version)"); x.add_argument("--proposition", required=True)
    x.add_argument("--scope", help='JSON e.g. {"strategies":["STR-.."],"holding_period":"swing"}'); x.add_argument("--supporting"); x.add_argument("--contradicting")
    x.add_argument("--status", default="hypothesis", choices=LESSON_STATUS); x.add_argument("--uncertainty"); x.add_argument("--test-plan"); x.add_argument("--limitations")
    x.add_argument("--cross-strategy-justification"); x.add_argument("--review-date"); x.add_argument("--reason"); x.set_defaults(f=cmd_add_lesson)
    x = s.add_parser("add-review")
    for o in ["scope", "included", "exclusions", "calculations", "findings", "proposed-changes"]:
        x.add_argument("--" + o)
    x.set_defaults(f=cmd_add_review)
    x = s.add_parser("retrieve")
    for c in CRITERIA:
        x.add_argument("--" + c.replace("_", "-"))
    for c in COMPARE:
        x.add_argument("--compare-" + c.replace("_", "-"), help="report (not filter) differences on this attribute")
    x.add_argument("--as-of"); x.add_argument("--limit", type=int, default=5); x.add_argument("--include-paper", action="store_true"); x.set_defaults(f=cmd_retrieve)
    x = s.add_parser("summary"); x.add_argument("--strategy-id"); x.set_defaults(f=cmd_summary)
    x = s.add_parser("export"); x.add_argument("--out-dir"); x.set_defaults(f=cmd_export)
    x = s.add_parser("backup"); x.add_argument("--out-dir"); x.set_defaults(f=cmd_backup)
    x = s.add_parser("delete"); x.add_argument("--episode-id"); x.add_argument("--all", action="store_true"); x.add_argument("--confirm"); x.set_defaults(f=cmd_delete)
    return p

def main(argv=None):
    a = build_parser().parse_args(argv)
    a.db = a.db or default_db()
    if a.cmd in ("export", "backup") and not a.out_dir:
        a.out_dir = os.path.join(os.path.dirname(os.path.abspath(a.db)), "exports" if a.cmd == "export" else "backups")
    try:
        a.f(a)
    except (TMError, sqlite3.Error, ValueError, KeyError, OSError) as ex:
        out({"ok": False, "error": str(ex), "saved": False, "note": "Nothing from this command should be reported as saved."})
        sys.exit(2)

if __name__ == "__main__":
    main()
