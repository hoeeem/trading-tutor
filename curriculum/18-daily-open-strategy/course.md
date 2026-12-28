# Daily Open Trade Strategy: course content
Source: CryptoCred's "Technical Analysis Series - Daily Open Trade Strategy" (course outline; referred to below as "the source"). The text follows the source faithfully; video timestamps are omitted. **[Tutor]** marks teaching aids and gap-filling sections added for this tutor, not source content. Every number in this skill is checked in Python using `dot_calc.py` (if missing, recompute in Python before stating). All tutor numbers are EXAMPLE numbers; results are in R only, never money.

**[Tutor] Historical case studies.** The four chart walkthroughs in Lesson 5 (BTC support reclaim, BTC resistance rejection, ADA bearish day, BNB/ETH chop) are past charts from the video used to illustrate the rules. The source gives no dates or prices for them, so never quote a price for them and never present them as current levels. Always say "in this historical example". Drills use freshly generated EXAMPLE numbers; for real charts use the playbook Live data rule; never invent a price.

## [Tutor] Shared definitions (reused from sibling tutors; don't redefine differently)
- **Swing high / swing low:** 3-candle fractal; HH/HL/LH/LL and structure breaks as the **Market Structure Tutor** teaches them.
- **HTF bias, choosing timeframes, native/adjacent timeframes (MTFA):** **Time Frames Tutor**; HTF→LTF zooming workflow: **Top-Down Approach Tutor**. This course only asks *whether* you have an HTF bias; how to form it is theirs.
- **Candles (OHLC, body, wick, colour) and candle patterns:** **Candlestick Charts Tutor**; L1 here is only a refresher.
- **Support/resistance, S/R flips, deviations/SFPs, reclaims of a level:** **Horizontal Support/Resistance Tutor**.
- **Stops, R multiples, position sizing, risk %:** **Risk Management Tutor**; here only the R arithmetic and the one fixed-R sizing formula.
- **Entry triggers (limit vs candle close vs market):** **Entry Triggers Tutor**. Here a "reclaim" is taken as an execution-timeframe (5m/15m/1H) candle close back across the DO; a wick through is not a reclaim.
- **Targets at the nearest opposing level:** **First Trouble Area Tutor**. Managing the trade after entry: **Trade Management Tutor**. Algo/aggressive order flow, trapped traders: **Market Microstructure Tutor**. Retest entries: **Retests Tutor**. Failed patterns: **Pattern Failure Tutor**.

## [Tutor] Glossary
DO: Daily Open, the open price of the daily candle at 00:00 UTC. HoD/LoD: high/low of day so far. HTF/LTF: higher/lower timeframe. Trend Day / Expansion Day: a day that moves strongly one way and closes with a large real body in that direction. Reclaim: an LTF close back above the DO after trading below it (mirror: a close back below after trading above). Morning flush/push: the early move to the wrong side of the DO that sets the LoD/HoD. Candle Open Drive: a fast one-sided move away from the DO from the open with no wick on the open side. Fade: trade against a move, expecting mean reversion toward the open. Scratch: exit near breakeven before the stop. Attempt: one entry on the setup; a re-entry is attempt 2. R: one unit of initial risk (entry to stop). Weekly/Monthly open: the same idea on the weekly/monthly candle ([Tutor], advanced module).

## [Tutor] Formula sheet (compute in Python with dot_calc.py; EXAMPLE numbers)
- R long = (target − entry) ÷ (entry − stop); R short = (entry − target) ÷ (stop − entry). Realised R = (exit − entry) ÷ (entry − stop) for longs (signed; stopped = −1R).
- Trend-day long: DO 100, LoD 97, reclaim entry 100.5, HTF target 108 → stop 97, risk 3.5, **2.14R**; a 2R target would be **107.5**. Short: DO 200, HoD 206, entry 199, HTF support 185 → stop 206, risk 7, **2.0R**.
- Drive fade (up-drive → short): DO 50, drive high 54, entry 53.5, stop just beyond at 54.3 → risk 0.8, target the DO 50 → **4.38R**. Down-drive (→ long): DO 80, low 76, entry 76.5, stop 75.5 → **3.5R**.
- Fixed-R sizing: stop distance % = |entry − stop| ÷ entry × 100; position notional (% of account) = risk % ÷ stop distance %. Risk 1%, entry 100.5, stop 97 → stop 3.48% → **28.7%** of the account; stop 99 → 1.49% → **67.0%**. Wider stop = smaller size; the R risked stays 1R.
- Attempt budget: −0.2R scratch, −1R stop, +2.5R winner → net **+1.3R**.
- Bars to revert (Exercise 2, [Tutor] convention): count LTF bars after the drive's extreme bar until a bar tags the DO. EXAMPLE up-drive, DO 100, 1H (low, high): (100, 101.6), (101.2, 103.1), (102.8, 104.6), (102.1, 104.2), (100.9, 102.7), (99.8, 101.5) → extreme on bar 3, DO tagged on bar 6 → **3 bars later**.
- Time: 00:00 UTC = 00:00 London in winter (GMT) and **01:00** in summer (BST); New York 19:00 (winter) / 20:00 (summer) the previous evening; Tokyo 09:00; Singapore 08:00.

## [Tutor] Fact-check notes (numbers in dot_check.py; flags are teaching notes, the source is kept as written)
- F1 **Conditional, not guaranteed.** A trend-day reclaim (L3) is a conditional setup: it only applies with the three prerequisites, and it still loses sometimes. Case 1's "captured the whole trend-day expansion" is one historical example (and the entry at the reclaim misses the move from the LoD up to the DO). The source gives no win rate; never quote one.
- F2 **"50/50 coin toss"** (exam Q1) is the author's framing of mechanical cross-trading, not a measured statistic. Likewise "statistically likely to mean-revert" (4.1) and "most markets trade both sides of the open" (1.2) are the author's observations with no numbers given. Learners can measure them in Exercises 1–2.
- F3 **"Zero wicks."** 4.1 says a drive has no wick on the open side ("without building a lower or upper wick"); Exercise 2 says "zero wicks". A candle with no wick on either side is rare; teach "no wick on the open side (open ≈ low for an up-drive, open ≈ high for a down-drive)".
- F4 **Case 2 label.** The source calls Case 2 a "failed drive", but its mechanics (push above the DO into resistance to set the HoD, then back below the DO; short with the stop at the HoD) are the L3 bearish trend-day rule, not an L4 drive fade (a fade targets the DO; Case 2 enters at the DO). Teach it under L3 rule B.
- F5 **Re-entry vs "strict" invalidation.** L3 says the stop is strictly at the LoD/HoD; exam Q4 says a stop-out "does not invalidate the setup". Both hold if attempt 2 is a new instance of the script: price makes a new LoD, reclaims the DO again, and the new stop is the new LoD. Re-entering without a fresh reclaim is not the rule (M13).
- F6 **Drives vs HTF bias.** The source doesn't say how a drive fade interacts with a high-conviction trend-day bias. [Tutor] view: L2's prerequisites apply to every DO trade, so a fade is cleanest when the drive runs into an HTF level; fading a drive in the direction of your own strong bias is a conflict. Note it and treat it as lower quality or skip.
- F7 **00:00 UTC.** The crypto daily candle opens at 00:00 UTC on Binance and most crypto charts, but a chart's timezone setting can shift the candle; check it. Forex and stock "daily opens" are session-based (e.g. forex usually 17:00 New York); this course is crypto-centred, so say so to non-crypto learners. In London, 00:00 UTC is 01:00 local in summer (BST).
- F8 **Colour conventions.** Green = close > open is the common default; some platforms let users invert colours. A green candle is not a trend (M8).
- F9 **Exercise 1 categories.** (a) and (b) describe the early script; the drill should also log the daily close (a reclaim that closes red is not a bullish trend day). Days that were one-sided from the open (no wick across the DO) are logged as [Tutor] category (d) drive; days that went one way first and closed there with only a small wick across the DO as (o) other.
- F10 **Exercise 2 counting.** "How many bars later" is unspecified; this tutor counts from the drive's extreme bar (formula sheet) and asks learners to state their convention.

## [Tutor] Teaching order
L1 §1.1→1.4 → L2 §2.1→2.3 → L3 §3.1→3.4 → L4 §4.1→4.3 → L5 §5.1→5.4 → Exercise 1 (set after the L3 mini quiz; runs 10 days) → Exercise 2 (after the L4 mini quiz) → final exam (quiz.md) → Advanced module in the Ongoing stage.

## Lesson 1: Candlestick refresher & core microstructure principles
### 1.1 OHLC anatomy (diagram `wick_both`)
Every candle has an Open, High, Low and Close. Bullish (green): close > open. Bearish (red): close < open.
[Tutor] Example: O 100, H 104, L 97, C 103 → green, upper wick 1, lower wick 3, body 3.
### 1.2 The universal wick observation
Most markets trade both sides of the open on any given day. Whether trending up, down or chopping, almost every daily candle prints a wick on both sides during its 24-hour life.
### 1.3 The Daily Open (DO)
The DO is the starting price of the daily candle, anchored at 00:00 UTC. [Tutor] Convert it to the learner's zone (formula sheet; F7).
### 1.4 Acronyms
DO (Daily Open), HoD (High of Day), LoD (Low of Day), HTF (Higher Timeframe), LTF (Lower Timeframe), Fade (step in front of a move to trade mean reversion back toward the open).

## Lesson 2: The core premise: why the Daily Open matters
### 2.1 The danger of "Daily Open dogma" (diagram `chop`)
Retail treats the DO as magic support/resistance in a vacuum: buy every tick above, sell every tick below. Applied blindly without broader context, trading every cross of the DO gives choppy, random drawdowns and a net-losing strategy.
### 2.2 Three prerequisites to make the DO tradable
1. **HTF directional bias:** a macro view on whether today is likely a Trend Day / Expansion Day, and whether price should expand up or down.
2. **Structural confluence:** the DO must align with an existing HTF level (Daily S/R, Weekly levels, major swing highs/lows) rather than floating in the middle of nowhere.
3. **LTF execution triggers:** use intraday timeframes (5m, 15m, 1H) to time the entry once daily candle behaviour confirms the bias.
### 2.3 [Tutor] No HTF level near the DO = no trade
The source requires structural confluence but doesn't say what to do without it. Rule here: if no HTF level sits where the morning probe (the LoD flush or HoD push) is happening, the DO is "floating" and there is no trade that day; log it as a skip. There is no fixed distance in the source; judge it by whether the wick actually reached the level. EXAMPLE: DO 100, LoD 96.8, Daily support 96.5 → the flush tested the level (confluence). Same day with the nearest support at 90 → floating, skip. Skipping is a valid outcome, not a missed trade.

## Lesson 3: Context 1: the DO for Trend Days / Expansion (continuation)
With a high-conviction HTF directional bias that today will trend strongly one way, use the DO to catch trend-day continuation.
### 3.1 Two subcategories
- **Type 1: catching the impulse AT structure.** Price sits at a key HTF level (support/resistance) but has not yet reacted or expanded away. Price taps the HTF level, interacts with the DO, and triggers a clean reversal or continuation drive.
- **Type 2: catching the impulse AWAY FROM structure.** Price has already broken away from a key HTF level, offering no retest entry, but strong momentum signals continuation. Use the DO as an intraday pivot to jump on board an ongoing trend day.
### 3.2 Mechanical rules (diagrams `trend_long`, `trend_short`)
**A. Bullish trend day.** HTF bullish bias (expect a green real-body close). Script: price opens at 00:00 UTC, drops below the DO (forming the LoD / lower wick), then reclaims back above the DO. **Entry:** buy the reclaim of the DO on an intraday timeframe (5m/15m/1H). **Invalidation (stop):** strictly at the LoD set during the initial morning flush.
**B. Bearish trend day.** HTF bearish bias (expect a red real-body close). Script: price opens at 00:00 UTC, rallies above the DO (forming the HoD / upper wick, into HTF resistance), then drops back below the DO. **Entry:** sell the move back below the DO on an intraday timeframe. **Invalidation:** strictly at the HoD set during the morning push.
[Tutor] EXAMPLE: DO 100, LoD 97, 1H close back above at 100.5 → long, stop 97, risk 3.5. Short: DO 200, HoD 206, entry 199 → stop 206, risk 7.
### 3.3 [Tutor] Targets and fixed-R sizing
The source names no take-profit for trend days. Educational options, all measured in R: (1) the next HTF level in the trade's direction (prior Daily/Weekly S/R or swing; the First Trouble Area Tutor goes deeper); (2) a fixed R multiple as a planning check (e.g. 2R = entry + 2 × risk); (3) holding for the daily close as the "expansion" target, managed per the Trade Management Tutor. EXAMPLE: long 100.5, stop 97, HTF resistance 108 → 2.14R; 2R level 107.5. Short 199, stop 206, HTF support 185 → 2.0R. If the nearest HTF level offers little R, that's a reason to skip, not to move the stop closer.
Sizing: risk a fixed fraction per trade (1R) and let the stop distance set the size: position % = risk % ÷ stop distance %. EXAMPLE: risk 1%, entry 100.5, stop 97 → 3.48% → 28.7% of the account; stop 99 → 67.0%. Never tighten the stop above the LoD to "afford" more size; the stop comes from structure (Risk Management Tutor owns sizing).
### 3.4 [Tutor] Which context today?
Before 00:00 UTC, write down: bias (up/down/none), the HTF level near the DO (or "none → skip", 2.3), and which script you are waiting for (A, B, or drive fade). No bias → no trend-day trade.

## Lesson 4: Context 2: the DO for mean reversion ("Candle Open Drives")
When markets make a fast one-sided opening drive straight away from the DO without building a lower or upper wick, mean reversion setups become actionable.
### 4.1 Mechanics (diagram `drive_fade`)
- **What a drive is:** an algo or aggressive morning flow shoots price vertically away from the DO right at midnight UTC without pulling back.
- **Principle:** most candles/timeframes trade both sides of the open, so a candle driving entirely one way with no wick is unbalanced and statistically likely to mean-revert to the DO to fill the missing wick (F2: the author's principle, not a measured figure).
- **Setup:** fade the extreme of the morning drive, targeting a return all the way back to the DO on the other side.
- **Invalidation:** just beyond the extreme high/low of the drive.
[Tutor] EXAMPLE: DO 50, up-drive to 54, fade short 53.5, stop 54.3, target 50 → 4.38R.
### 4.2 Discipline and the noise warning
Open Drives can be choppy and psychologically gruelling because you trade against immediate momentum.
- **Rule 1:** the drive must be a visible, high-momentum move, not a tiny 5-minute noise blip.
- **Rule 2:** budget for the market testing your stop, or needing more than one attempt around the level, before completing the mean-reversion pull.
### 4.3 [Tutor] Budgeting attempts in R
Decide before the day how many attempts you allow (e.g. two) and what that costs at most (two full stops = −2R). Each attempt needs the setup to re-form, with its own stop beyond the new extreme. EXAMPLE: −0.2R scratch, −1R stop, then +2.5R → +1.3R for the day. Rule 1 has no number in the source; in Exercise 2 learners may set their own "visible" threshold (e.g. compared with recent bar ranges) and test it; it is their rule, not the source's.

## Lesson 5: Live chart walkthroughs & case studies (historical examples)
### 5.1 Case 1: BTC/USD DO continuation (daily support reclaim)
BTC had a bullish HTF bias after respecting daily support. Price dipped slightly below the midnight DO to set the LoD lower wick, reclaimed the DO on the 1H chart and expanded vertically. Entry on the reclaim with the stop at the LoD wick low captured the whole trend-day expansion (F1). [Tutor] Type 1, rule A.
### 5.2 Case 2: BTC/USD DO rejection at HTF resistance ("failed drive")
BTC rallied into major daily resistance just after the open. Price pushed above the DO into resistance (setting the HoD), failed to sustain acceptance and broke back below the DO on the hourly. A short on the move back below the DO with the stop at the HoD high gave an effortless downside rotation. [Tutor] Rule B (F4).
### 5.3 Case 3: ADA/USD bearish trend day & reclaim walkthrough
Price opened, pushed slightly higher into daily resistance, failed and broke back below the DO. A short on the break below the DO with the stop at the HoD captured the structural downside expansion.
### 5.4 Case 4: BNB/USD & ETH/USD managing chop and multi-touch entries
LTF execution around the DO can have choppy retests. If a setup is high conviction, be prepared to trade around the level more than once (a small scratch on attempt 1, re-engage on attempt 2) as a normal part of intraday execution (F5, 4.3).

## Practical assignments
**Exercise 1: 10-Day Daily Open Mapping Drill.** Open a 1H or 15m chart of BTC/USD or ETH/USD. For 10 consecutive days plot a horizontal line at the 00:00 UTC DO. Log whether price: (a) flushed below the DO first (lower wick) then reclaimed it upward (bullish trend day); (b) rallied above the DO first (upper wick) then dropped below (bearish trend day); (c) chopped across both sides without a clear drive. [Tutor] Also log the daily close colour, whether an HTF level was near the DO, (d) drive days and (o) other one-sided days (F9). [Tutor] Drill convention for (c): three or more DO crosses on LTF closes.
**Exercise 2: Backtesting Candle Open Drives.** On a 1H chart of a major asset find 3 instances where price drove vertically away from the midnight DO in a straight line with zero wicks (F3). Measure how many bars later price mean-reverted to tag the DO on the opposite side (F10).

## Source mastery exam (source answers; used in quiz.md)
1. Why warn against trading crosses of the DO blindly without HTF context? **The market frequently trades both sides of the DO on any given day. Trading every cross mechanically without structural context or directional bias turns the strategy into random "50/50 coin-toss" chop (F2).**
2. Exact mechanical rules for a bullish trend-day continuation? **(1) HTF bullish bias; (2) price opens, flushes below the DO (LoD lower wick), then reclaims above it; (3) buy the reclaim on an intraday timeframe (5m/15m/1H); (4) invalidation strictly at the LoD wick low.**
3. What is a Candle Open Drive and how is it traded? **Price shoots vertically away from its open in a fast one-sided move with no wick (on the open side). Fade the extreme of the morning drive, target a return to the DO, stop just beyond the drive extreme.**
4. Why be prepared to trade around a DO level "more than once"? **HTF levels and daily opens often see intraday chop, fakeouts and retests before the true move. A stop-out or scratch on attempt 1 doesn't invalidate the setup; re-engaging on attempt 2 is part of execution (F5).**
5. Where is the stop for (a) a bullish DO reclaim, (b) a bearish DO breakdown? **(a) The LoD from the morning flush; (b) the HoD from the morning push.**
6. Difference between Type 1 and Type 2 continuation? **Type 1 catches the impulse while price sits at a key HTF level that has not yet expanded; Type 2 catches it after price already broke away from a key level without an easy retest, using the DO as a momentum pivot.**

## [Tutor] Advanced module (Ongoing stage; one topic per session, each with a check question)
- **A1 Weekly open (WO).** The same idea one timeframe up: the weekly candle opens Monday 00:00 UTC (Binance). Trend week long: WO 1000, low of week 960, reclaim entry 1005, prior weekly resistance 1110 → stop 960, **2.33R**. Bias now comes from the Monthly/Weekly chart; execution from 4H/1H (Time Frames Tutor for pairing).
- **A2 Monthly open (MO).** Opens 00:00 UTC on the 1st. Short: MO 40, high of month 44, entry 39.6, HTF support 33 → stop 44, **1.5R**. Fewer setups, wider stops, smaller size for the same 1R.
- **A3 Stacking opens.** When the DO sits at the WO or MO and an HTF level, the structural-confluence prerequisite is stronger; when they disagree (above the WO, below the DO) note the conflict and lower conviction. Still a judgment, not a statistic.
- **A4 Chop filters (combine with 2.3).** Skip or cut to one attempt when: no HTF level near the DO; the DO sits mid-range of the prior day; price has already crossed the DO three or more times on 1H closes (Exercise 1 category c); the "drive" fails your own Rule 1 threshold. Measure each filter's effect yourself on Exercise 1/2 logs, in R; the source gives no figures.
- **A5 Your own DO playbook.** Write the pre-session checklist (3.4), the scripts A/B/fade with stops, targets in R, size rule and attempt budget; critique it against L2.

## [Tutor] Course wrap-up pointer
On finishing, offer further practice here (playbook Ongoing stage). If asked what to study next, mention other tutors on the learner's card (or that later modules in this curriculum cover related topics) without prescribing an order.
