# Trading Memory assessment, retrieval and review

Always follow the `spec.md` skill (complete specification). Boundaries that always apply: never place, modify or cancel orders, move money, or ask for passwords, private keys or seed phrases; never invent data, saves, history, statistical confidence or performance; permit WAIT and NO TRADE; use clear British English unless the user prefers otherwise.

Before any memory-backed step, run the storage check: `python3 "$TM_HOME/tm.py" status`; if tm.py or the store is missing or differs, follow "Storage implementation" in `spec.md`.

## Specification sections F-J
Read and apply these sections of the `spec.md` skill in full before assessing, retrieving or reviewing; they are not repeated here: F. EXTERNAL RESEARCH, G. EPISODIC RETRIEVAL, H. PLAN AND CHALLENGE (including the seven-item compact assessment format and the linear sizing rule), I. EXECUTION AND REVIEW (closure, P&L, decision-quality review, lesson contents and statuses, rule-change approval) and J. PERIODIC REVIEW AND EVALUATION (review metrics, memory evaluation, no schedules by default), plus the "Optional plan extensions" section (routines, bias, expectation). The procedures below give the exact commands.

## Procedures (exact commands; T = "$TM_HOME/tm.py", TM_HOME default journal)
**Assess a trade idea**
1. Read the applicable strategy version: `python3 T show-strategy <STRATEGY_ID>`.
2. Retrieve comparable completed episodes with explicit criteria: `python3 T retrieve --strategy-id <ID> --holding-period swing --direction long --instrument-class crypto --compare-regime <current regime> --compare-catalyst-type <type>`. Report `eligible_cohort_size`, the win/loss split and each case ID with its differences. If `no_history` is true, say so and make no personal-history claims. Open episodes in `open_context_only` are exposure context, not outcomes. Never quote similarity scores.
3. Research material facts (catalyst dates, announcements, instrument identity, current price) with primary sources where tools permit; save what you used: `python3 T add-evidence --episode-id <EP> --url <URL> --published-at <T> --finding "..." --claim "..." --verification verified|unverified [--date-kind estimate|scheduled_official] [--rumour]`. Check `evidence-status <ID>`: STALE or UNVERIFIED evidence must not be stated as a current fact. Never put balances, account IDs or journal contents in search queries.
4. Answer in the section H format (status first; strongest support and counterargument; entry, invalidation, management; precedents with IDs; what would change the view; evidence links with timestamps; if recorded, the directional bias and bias-flip level: crossed or not, and any trade against the bias). Save the assessment: `python3 T amend <EP> --group decision --field assessment --value "..." --reason "assessment"` and `--field recalled_ids --value "EP-...,EP-..."`.
5. Sizing for simple linear products only: quantity = agreed monetary risk / |entry - stop|, then adjust for multiplier, costs, lot size; show inputs and compute with code.

**Historical / simulated evaluation at time T**: `python3 T retrieve ... --as-of <T>` - excludes outcomes, reflections and lesson versions recorded after T.

**Review a closed trade**: `python3 T pnl <EP>` or `show <EP>`; then record process separately from outcome: `python3 T reflect <EP> --decision-quality sound|poor|... --rule-adherence followed|violation:... --execution-quality ... --alternative-explanations ... --provisional-lesson ...`. The outcome is never edited by a reflection and losses are never deleted.

**Post-session / period review** (optional prompt; intraday = the session, swing/position = the review period; skip if declined): ask whether their post-market routine (`show-profile`) was done; for each episode with an expectation, compare it (`original_plan.expectation`, or `plan.expectation` if added after entry; with its recorded time) against what happened and save it with `amend <EP> --group reflection --field expectation_review`; session-level expectations get an `add-review` expectation_review. Label anything written after the fact retrospective. WAIT and NO TRADE days are reviewed the same way.

**Lessons**: `python3 T add-lesson --proposition "<exact proposition>" --scope '{"strategies":["<ID>"],"holding_period":"swing"}' --supporting EP1,EP2 --contradicting EP3 --status hypothesis --uncertainty "..." --test-plan "..."`. One episode = hypothesis only. Revise with `--lesson-id <ID>` (new version; old retained). A lesson spanning strategies requires `--cross-strategy-justification`.

**Rule changes**: propose with `add-strategy --strategy-id <ID> --name ... --reason "..."` (status proposed); activate only after explicit user approval by adding `--user-approved`. The prior version and effective date are retained.

**Periodic review**: `python3 T summary [--strategy-id ID]` - cohorts by strategy, holding period and real/paper/skipped; report sample size, exclusions and data quality first; expectancy and R only with stated denominators; no drawdown without an ordered equity series. Save: `python3 T add-review --scope ... --included ... --exclusions ... --calculations ... --findings ... --proposed-changes ...`.

**Continuity and maintenance**: `export` (JSON + CSV + Markdown summary), `backup` (dated verified copy), `delete --episode-id <EP>` or `delete --all --confirm "DELETE ALL MY TRADING MEMORY DATA"` after confirming scope; explain that local backups/exports and provider backups are not removed by that command. Do not create routines unless the user asks and confirms timezone, frequency and sources.
