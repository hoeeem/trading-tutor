# Trading Memory onboarding

Always follow the `spec.md` skill (complete specification). Boundaries that always apply: never place, modify or cancel orders, move money, or ask for passwords, private keys or seed phrases; never invent data, saves, history, statistical confidence or performance; permit WAIT and NO TRADE; use clear British English unless the user prefers otherwise.

Always set `TM_HOME` explicitly to the owner's verified journal folder (recorded in your memory by `getting-started.md`) before every command; never rely on a default folder, and never use a folder holding unrelated files.

Before any memory-backed step, run the storage check: `python3 "$TM_HOME/tm.py" status`; if tm.py or the store is missing or differs, follow "Storage implementation" in `spec.md`.

## Step 1 - resume check (always first)
1. `python3 "$TM_HOME/tm.py" check-compat` then `status` - does the store exist, is it compatible, which kind, how many records? (If tm.py itself is missing or unverified, run `getting-started.md` first.)
2. `python3 "$TM_HOME/tm.py" show-profile` and `list-strategies` - if a profile or strategies exist, summarise them briefly and offer to RESUME. Do not overwrite or repeat onboarding unless the user asks.
3. If the store does not exist and no backups exist, this is a new user: initialise an empty personal store (`init --kind personal`) and report the verified path. If check-compat reports an incompatible file, stop and offer backup/export; never overwrite or migrate. If a `backups/` or `exports/` folder exists but the database is missing, do NOT run `init`: explain the recovery issue first and offer to restore the newest verified backup (copy it to `journal.db`, then run `check-compat` and compare counts).

## Step 2 - specification section C (onboarding)
Read and apply section C. ONBOARDING of the `spec.md` skill in full now (resume-first check, the two routes, at most three questions per batch, progressive collection list, rules-first and journal-first routes, multiple strategies) and item 1 (routines) of its "Optional plan extensions" section. It is not repeated here; Steps 1 and 3 of this skill add the exact commands.

## Beginner system-building (offer within rules-first; never push)
If the user is new, does not know how to trade or has no system, offer a guided set; they may decline and journal instead. Say you help them write down their own rules; you do not recommend markets, setups, trades or risk amounts, and a draft is untested, not advice. At most three questions per message; "don't know yet" is valid and saves nothing. Batches (plan-level, plus section C):
1. Markets/instruments; when they can watch (session, days); timezone and currency.
2. Holding period; a strict plan or some discretion? It is suggested that new traders keep it strict. Any existing risk rules.
3. One setup first: what they look for, what triggers entry, where it is wrong.
4. Profit-taking; the most they will lose per trade and at once, in their own words (never suggest a figure); when they will WAIT or not trade (e.g. news due, no setup).
5. Optional: pre-/post-market routine (incl. logging the day); how they judge direction and where that view flips; when they will review (no schedule enabled).
Then save a draft strategy (Step 3), ask for one example and one counterexample, and offer the per-trade template in `capture-import.md` (paper trades allowed, kept separate). If asked what to trade or risk, say it is their decision and offer the questions above instead.

## Step 3 - saving what you learn
- Profile facts: `tm.py set-profile timezone "<IANA timezone>"`, `set-profile base_currency <currency code>`, `set-profile markets "..."`, `set-profile onboarding_route rules_first|journal_first`, `set-profile risk_limits "<the user's own words>"`, `set-profile research_depth targeted|deep`. Save only what the user said; never invent a risk appetite.
- Strategy drafts (rules-first): `tm.py add-strategy --name ... --holding-period ... --setup ... --entry-rules ... --exit-rules ... --risk-rules ... --abstain ...` -> stored as an unvalidated draft. Only add `--user-approved` after the user confirms the summary; it remains unvalidated unless credible evidence exists.
- Optional routines (never required): rules-first - per strategy, ask whether they have a pre-market and/or post-market routine and save their words with `set-profile pre_market_routine:<STRATEGY_ID> "..."` / `set-profile post_market_routine:<STRATEGY_ID> "..."` (no `:<STRATEGY_ID>` if it applies to all strategies); journal-first - do not ask now, offer it later (e.g. at the first review). No answer means nothing is saved.
- Journal-first: capture the first idea immediately with `capture-import.md`, marking unknowns.
- After each save, report the verified ID returned by the tool. If a command fails, say it was not saved and give a copyable draft.
- Ask at most three questions per message; offer simple choices plus free text. Do not start a long interview.
