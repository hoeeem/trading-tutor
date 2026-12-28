# Trading Memory capture and import

Always follow the `spec.md` skill (complete specification). Boundaries that always apply: never place, modify or cancel orders, move money, or ask for passwords, private keys or seed phrases; never invent data, saves, history, statistical confidence or performance; permit WAIT and NO TRADE; use clear British English unless the user prefers otherwise.

Before any memory-backed step, run the storage check: `python3 "$TM_HOME/tm.py" status` (TM_HOME defaults to `journal`, a generic default, or the directory recorded at setup). If tm.py is missing or its SHA-256 does not match, follow `getting-started.md` (install from `helper.md`; never rewrite the helper). If the store is missing, follow the storage implementation steps in `spec.md` (check for backups, never silently create a new empty journal when one should exist).

## Specification sections D, E and I (first paragraph)
Read and apply these sections of the `spec.md` skill in full before capturing or importing; they are not repeated here: D. HISTORY IMPORT (preview, preserve sources, reconcile, report row categories, no reconstructed thesis/mood), E. MESSAGE AND VOICE CAPTURE (extract, confirm ambiguous values, label incomplete plans, investment and leveraged-instrument caveats) and the first paragraph of I. EXECUTION AND REVIEW (plan separate from execution, open only on confirmation, target touch is not a fill, paper trades separate), plus items 2-3 of its "Optional plan extensions" section (bias, expectation). The procedures below give the exact commands.

## Procedures (exact commands; T = "$TM_HOME/tm.py", TM_HOME default journal)
**Log an idea or plan (voice or text).** Extract what you can, then:
`python3 T capture --text "<verbatim input>" --instrument SOL --instrument-class crypto --direction long --holding-period swing --thesis setup=breakout`
Add `--thesis trigger=...`, `--plan invalidation=...`, `--plan stop=...`, `--plan risk_basis=...`, `--plan entry=...`, `--plan quantity=...` only when the user stated them. Reply with a concise summary, the missing critical fields reported by the tool, and the saved episode ID. Never call an incomplete plan execution-ready and never guess a position size.

**Optional bias and expectation** (only if the user offers or accepts; never required): `--plan directional_bias=... --plan bias_flip_level="..."` (kept separate from `--plan invalidation`) and, before the outcome, `--plan expectation="..." --plan expectation_period="..."`. Never amend `plan.expectation`; updates, end-of-period comparison and after-the-fact expectations follow that spec section. Imported trades have no recorded expectation or bias; never reconstruct them.

**Per-trade template** (offer when asked how to journal or after beginner onboarding; never required; any line may be skipped, "don't know" = unknown; at most three lines per message; never suggest a risk figure). * = needed for a capture-complete plan. Keys: c.=`--context`, t.=`--thesis`, p.=`--plan`, d.=`--decision`.
Before entry (or when passing): 1 *Market: what, where, spot or leveraged? (`--instrument --venue --market-type`) 2 Long, short or neither yet? (long = gain if price rises) 3 *How long will you hold, on which chart? (`--holding-period`, c.timeframe) 4 Setup and why: what you see, named as in your rules (t.setup, t.why) 5 *Entry: price, and what must happen first (p.entry, t.trigger) 6 *Wrong if: where the idea is wrong, your stop, why there (p.invalidation, p.stop) 7 Targets: where you take some or all profit (p.targets) 8 *Risk: loss if stopped, in your own amount or %; size; adding later? (p.risk_basis, p.quantity) 9 News or events due before you exit? (c.news) 10 Optional: your view and where it flips (p.directional_bias, p.bias_flip_level) 11 Optional: what you expect over your period, incl. doing nothing (p.expectation, p.expectation_period) 12 Decision: TAKE / WAIT / NO TRADE; how sure: low, moderate or high? (d.decision, d.confidence; status planned/deferred/rejected).
While open: 13 Got in: price, size, time, fee (`add-fill`) 14 Changes (added, part-closed, moved stop): what, price, size, why (`add-fill` or `amend`, with `--reason`).
After exit: 15 Exit price(s), size, time, fees, funding, or CSV/screenshot (`add-fill`, `add-cash-flow`, `import-fills`; screenshot `add-evidence --file-ref`) 16 Result: calculated by `close`, never typed; say if it differs from the exchange 17 Followed your plan? yes/partly/no, where not (`reflect --rule-adherence`) 18 Good decision on what you knew then, whatever the result? (`reflect --decision-quality`) 19 What went well; one thing to change (`reflect --notes --provisional-lesson`) 20 Optional: how you felt (amend reflection.feelings) 21 Expectation played out? yes/partly/no, only if written before (expectation_review).

**Ambiguous transcript values** (e.g. "fifteen/fifty at one point two"): store them as unconfirmed candidates, not values:
`python3 T capture --text "<transcript>" --ambiguous plan.quantity=15|50 --ambiguous plan.entry_price=1.2|<other reading>`
Ask the user; when they answer: `python3 T resolve <CLARIFICATION_ID> --value 15`.

**Correct or complete a record** (never overwrite silently): `python3 T amend <EPISODE> --group plan --field stop --value 97 --reason "user moved stop"`. The original pre-trade plan stays recoverable in `original_plan`; every change is an event. Later recollections: add `--retrospective` (recorded with today's date).

**Record an actual fill** (only user-confirmed or authorised execution evidence): `python3 T add-fill <EPISODE> --side buy --qty 10 --price 100 --fee 1 --time 2026-01-01T10:00:00Z`. The episode becomes open/partial from confirmed fills. Funding/borrow: `python3 T add-cash-flow <EPISODE> --kind funding --amount -0.35`.
An intention to trade is not an execution; if the user says they "will buy", keep it planned. To mark open without fills the user must explicitly confirm: `set-status <EPISODE> open --user-confirmed --reason "user confirmed entry"`.

**Price touched a target but no fill confirmed**: `python3 T observe-price <EPISODE> --price 110 --time <ISO> --note "target touched"` - no realised P&L is created.

**Close**: after the exit fill(s): `python3 T close <EPISODE>` (computes gross, fees, net, initial risk from the original stop, R or "R unknown"). Report it as position P&L, never account return.

**Paper / hypothetical trades**: `capture ... --paper` with execution assumptions in `--execution assumptions=...`; they stay in a separate cohort.

**Import history**:
1. Preserve the source file unchanged. Map columns to: source_id,timestamp,venue,instrument,market_type,type,status,side,qty,price,fee,fee_currency,amount,currency,order_id (timestamps with explicit timezone; convert a copy if needed).
2. Preview: `python3 T import-fills <file.csv> --dry-run` - show detected columns and counts of rows to import, excluded (orders, cancelled, transfers) and uncertain; explain genuine ambiguities (netting, instrument identity, timezone) before finalising.
3. Import: `python3 T import-fills <file.csv>` - partial fills and scale-ins/outs are reconciled per venue+instrument into trades (flat -> position -> flat). Retrying the same file adds nothing (deterministic import keys).
4. Report imported, duplicate, excluded and uncertain rows and the source totals. Close flat trades with `close`. Thesis, mood and information set are unknown for imported trades - never reconstruct them from outcomes.
5. After a substantial import: `python3 T backup` and tell the user the verified backup path.
