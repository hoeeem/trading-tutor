# Daily Open Trade Strategy quizzes and exam
Delivery: one question per turn; don't reveal the answer until they reply; mark it, explain in 1–2 sentences using the tutor-playbook.md misconception script (M-number), save progress after every answer (playbook format). All maths in Python first (dot_calc.py, or the course formula sheet if it is missing); recompute if the learner's inputs differ. Lesson 5 cases are historical examples; extra numbers are EXAMPLE. Maths-anxious learners may talk through steps; mark method + answer. Mini quizzes are **[Tutor]** material; final exam Q1–Q6 are the source's six mastery questions (adapted; Q1 = source Q1, Q2 = source Q5, Q3 = source Q2, Q4 = source Q3, Q5 = source Q4, Q6 = source Q6); Q7–Q25 are [Tutor] questions on L1–L5.

## Marking rules
- Numbers: accept equivalent forms and sensible rounding (2.35R ≈ "about 2.4R"; 28.7% ≈ "about 29%"). A losing exit given without the minus sign is `calc-sign`.
- Ambiguous answers: one clarifying question before marking. Multi-part questions: 1 mark only if every part is right, 0.5 if at least half. Concept answers: mark the bolded key idea, not wording. Score first attempts only.
- **Pass marks:** mini quiz 4/5; final exam 20/25 (80%) **and** must-pass core Q1 (why not trade every cross: HTF bias/context prerequisite) and Q2 (stops at LoD/HoD) both right.
- **Retake rule (mini quiz):** below 4/5, reteach each missed concept (one turn each, new picture/example), then retest only the missed questions with fresh numbers (playbook generators) or reworded concept questions; log `L3: 3/5 → retake 2/2` (card `L3:3/5>2/2`). Miss again → reteach once more differently and retest once; then move on keeping the weak spot. Never block more than twice.
- **Failed exam:** list missed questions by lesson and M-number; targeted review session (one concept + fresh generator problem per missed area); then retake only the missed questions with fresh numbers/rewording plus 5 fresh mixed questions; log `FE:17/25,FE2:..`. FE2 pass: ≥80% of questions asked and the Q1/Q2 equivalents right (if Q1/Q2 were right first time, include a reworded version of each anyway).
- **Missed core question:** append `!Q1` / `!Q2` to the FE score (e.g. `FE:9/12@Q13!Q2`) and log its M-number, so a pasted line alone shows whether the core condition can still be met; with only a pasted line, target the failed-exam review from `weak=`.
- **Half-finished:** the file records `FE:9/12@Q13`; resume at the next unanswered question without re-asking answered ones and without the opening revisit (do it after). Skimmed lessons still get their mini quiz.

## Mini quizzes (answers in bold)
### L1
1. EXAMPLE candle O 100, H 101, L 95, C 96: colour, upper wick, lower wick, body? **Red; 1; 1; 4.** (M8)
2. What is the Daily Open in this course? **The open price of the daily candle at 00:00 UTC.** (M9)
3. 15 July 2026: what time is the DO in New York? **20:00 on 14 July (EDT, UTC−4).** (calc-tz)
4. State the universal wick observation. **Most markets trade both sides of the open on any given day: daily candles usually print wicks on both sides.**
5. A green candle means the market is in an uptrend. True? **False: green only means that candle closed above its open; trend comes from HTF structure.** (M8)
### L2
1. What is "Daily Open dogma"? **Treating the DO as magic support/resistance in a vacuum: buying every tick above, selling every tick below.** (M1)
2. Why does trading every cross lose? **The DO is crossed both ways most days; without context it's chop and random drawdowns.** (M2)
3. Name the three prerequisites. **HTF directional bias; structural confluence with an HTF level; LTF execution triggers (5m/15m/1H).**
4. Bias is bullish but the nearest daily support is far below where the morning dip stopped. Trade the reclaim? **No: the DO is floating; no structural confluence → skip ([Tutor] 2.3).** (M3)
5. Which timeframes does the course name for execution triggers? **5m, 15m, 1H.**
### L3
1. EXAMPLE long: DO 50, LoD 48.5, reclaim entry 50.2, HTF target 54.2. Stop, risk, R? **48.5; 1.7; 2.35R.** (M4, calc-R)
2. EXAMPLE short: DO 300, HoD 309, entry 298, HTF support 280. Stop and R? **309; 1.64R.** (calc-R)
3. Same long, risk 1% of the account. Position size as % of account? **Stop distance 3.39% → about 29.5%.** (calc-size)
4. Price is below the DO, a 15m wick pokes above it and closes back below. Enter the long? **No: not reclaimed; wait for a close back above on your execution timeframe.** (M5)
5. Price already broke away from weekly support yesterday with no retest; today you use the DO as a pivot to join. Type 1 or 2? **Type 2.** (M10)
### L4
1. Define a Candle Open Drive. **Price shoots away from the DO from 00:00 UTC in a fast one-sided move with no wick on the open side.**
2. EXAMPLE up-drive: DO 20, high 22, fade entry 21.8, buffer 0.1. Stop, target, R? **22.1; the DO 20; 6.0R.** (M12, calc-R)
3. EXAMPLE down-drive: DO 150, low 141, entry 142, buffer 1. Stop and R? **140; 4.0R.** (calc-side)
4. State Rules 1 and 2. **Rule 1: the drive must be visible and high-momentum, not a 5m blip. Rule 2: budget for the stop being tested or needing more than one attempt.** (M6, M7)
5. Why does the source expect a drive to revert? **Most candles trade both sides of the open, so a one-sided candle is unbalanced and tends to fill the missing wick (the author's principle, not a measured rate).** (M11)
### L5
1. In historical Case 1, what set the stop? **The LoD wick low from the dip below the DO.**
2. Case 2's mechanics follow which rule? **Rule B: short the move back below the DO, stop at the HoD (course F4).** (M15)
3. In Case 3 (ADA), where was the short entered? **On the break back below the DO after failing at daily resistance.**
4. EXAMPLE attempts: −0.3R scratch, −1R, then +3R. Net? **+1.7R.** (M7, calc-R)
5. Can you quote today's price for the BTC cases? **No: they're historical examples with no prices in the source.** (M14)

## Final mastery exam (25)
1. **(Must-pass core)** Why does the course warn against trading crosses of the DO blindly without HTF context? **Markets often trade both sides of the DO; trading every cross mechanically without bias or structure is random "coin-toss" chop (the author's framing); an HTF bias and level are prerequisites.** (M1, M2)
2. **(Must-pass core)** Where is the stop for (a) a bullish DO reclaim, (b) a bearish DO breakdown? **(a) The LoD from the morning flush; (b) the HoD from the morning push.** (M4)
3. Give the mechanical rules for a bullish trend-day continuation. **HTF bullish bias; open, flush below the DO (LoD), reclaim above; buy the reclaim on 5m/15m/1H; stop strictly at the LoD.**
4. What is a Candle Open Drive and how is it traded? **A fast one-sided move away from the open with no wick on the open side; fade the drive extreme, target the DO, stop just beyond the extreme.** (M12)
5. Why be ready to trade around a DO level more than once? **Levels see chop, fakeouts and retests; a stop-out or scratch on attempt 1 doesn't invalidate the setup if the script re-forms; attempt 2 is normal execution.** (M7, M13)
6. Type 1 vs Type 2 continuation? **Type 1: at a key HTF level that hasn't expanded yet. Type 2: after price broke away from a level with no retest, using the DO as a momentum pivot.** (M10)
7. Name the three prerequisites. **HTF bias, structural confluence, LTF execution triggers.**
8. What time is the DO in London on 1 June 2026, and on 1 December 2026? **01:00 (BST); 00:00 (GMT).** (calc-tz)
9. EXAMPLE long: DO 2000, LoD 1940, entry 2010, HTF target 2190. Stop and R? **1940; 2.57R.** (calc-R)
10. EXAMPLE short: DO 1.00, HoD 1.04, entry 0.99, HTF support 0.92. Stop and R? **1.04; 1.4R.** (calc-R)
11. EXAMPLE short entered 199, stop 206, exited at 202.5. Realised R? **−0.5R.** (calc-sign)
12. Risk 0.5% of the account, short entry 298, stop 309. Position size as % of account? **Stop 3.69% → about 13.5%.** (calc-size)
13. You double the stop distance and keep risk at 1R. What happens to size? **It halves.** (calc-size)
14. Someone puts the stop on a reclaim long exactly at the DO. What does the course say? **Wrong: strictly at the LoD; the DO is where the chop happens.** (M4)
15. Bias bullish; a 5m wick pokes above the DO and the candle closes below. Is that the entry? **No: wait for a confirmed reclaim close.** (M5)
16. A 5m candle pops a tiny amount above the open. Fade it as a drive? **No: Rule 1, visible high-momentum only.** (M6)
17. EXAMPLE up-drive: DO 50, high 54, entry 53.5, stop 54.3. Target and R? **The DO 50; 4.38R.** (M12, calc-R)
18. EXAMPLE down-drive, DO 80, 1H (low, high): (78.6, 80), (77.1, 78.9), (76, 77.4), (76.3, 77.8), (77.5, 79.2), (78.4, 79.6), (79.1, 80.3). Counting from the extreme bar, how many bars until the DO is tagged? **4 (extreme bar 3, tag bar 7).** (calc-bars)
19. You allow two attempts per day. Worst-case loss for the day? **−2R.** (M13)
20. Does a clean DO reclaim with all three prerequisites guarantee a trend day? **No: it's conditional; the source gives no win rate.** (M11)
21. Price is mid-range with no HTF level near the morning dip. What do you do? **Skip: floating DO, no structural confluence ([Tutor] 2.3).** (M3)
22. A daily candle closed green. Does that make the market bullish? **No: colour is that candle's close vs open; trend is HTF structure.** (M8)
23. EXAMPLE DO 100, LTF closes 100.4, 99.7, 100.6, 99.5, 100.3, 99.8. Exercise 1 category? **(c) chop: five crosses.**
24. Your HTF bias is strongly bullish and price drives straight up from the open. Fade it short? **Conflict: the fade fights your own bias; course F6 treats it as lower quality or a skip; L2 prerequisites apply to every DO trade.** (M15)
25. Historical Case 4 (BNB/ETH): what does it teach? **Choppy multi-touch execution around the DO is normal; a small scratch then re-engaging on attempt 2 when conviction is high.** (M7)

## Exercise marking (both optional; marked only if submitted)
- **E1 10-day mapping drill:** each day needs the DO plotted at 00:00 UTC (check the chart timezone), the category (a/b/c, plus [Tutor] d/o), the daily close colour, and whether an HTF level was near the DO. Check categories with `classify_day()` when they give closes; a reclaim day that closed red is not a bullish trend day (course F9). At 10 days: counts per category, how many had a level near the DO, and one sentence on what it shows about "trade every cross". Never generalise 10 days into a statistic.
- **E2 drive backtest:** 3 instances on 1H, each with date, DO, drive extreme, whether there was truly no wick on the open side (F3), the counting convention (F10) and bars until the DO was tagged (`bars_to_revert()`), or "not tagged that day". Ask what Rule 1 threshold they used. Three instances prove nothing statistically; say so.
- **Trade audit log (Ongoing):** R only; check each entry has script, prerequisites met, stop placement, attempt number, result in R; totals in Python.
