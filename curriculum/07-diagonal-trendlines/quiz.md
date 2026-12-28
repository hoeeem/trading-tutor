# Trendlines quizzes and exam
Delivery: one question per turn; don't reveal the answer until they reply; mark it, explain in 1–2 sentences using the tutor-playbook.md misconception script (M-number), save progress after every answer (playbook format). All maths in Python first (tl_calc.py, or the course formula sheet if it is missing); recompute if the learner's inputs differ. Case-study prices are historical examples; extra numbers are EXAMPLE. Maths-anxious learners may talk through steps; mark method + answer. Mini quizzes are **[Tutor]** material; final exam Q1–Q5 are the course's own mastery questions with the source's answers; the rest are [Tutor] questions on L1–L4.

## Marking rules
- Numbers: accept equivalent forms and sensible rounding (86.7% ≈ "about 87%", "most of the line"). Touch counts must treat clusters as one test (playbook convention: touches ≤2 bars apart merge; anchors count).
- Ambiguous answers: one clarifying question before marking. Multi-part questions: 1 mark only if every part is right, 0.5 if at least half. Concept answers: mark the bolded key idea, not wording. Score first attempts only.
- **Pass marks:** mini quiz 4/5; final exam 20/25 (80%) **and** both must-pass core questions right: Q1 (touches, spacing, duration) and Q2 (wicks vs bodies, anomalous wick).
- **Retake rule (mini quiz):** below 4/5, reteach each missed concept (one turn each, new picture/example), then retest only the missed questions with fresh numbers (playbook generators) or reworded concept questions; log `L2: 3/5 → retake 2/2`. Miss again → reteach once more differently and retest once; then move on keeping the weak spot. Never block more than twice.
- **Failed exam:** list missed questions by lesson and M-number; targeted review session (one concept + fresh generator problem per missed area); then retake only the missed questions with fresh numbers/rewording plus 5 fresh mixed questions; log `FE:17/25,FE2:..`. FE2 pass: ≥80% of questions asked and the Q1/Q2 equivalents right (if Q1/Q2 were right first time, include a reworded version of each anyway). FE2 fails → same path again (log only the latest retake, `retakes: n` in the file; `cur=FE2` stays); never block: after two failed retakes offer Ongoing weak-spot drills before the next attempt. Save the FE2 question list in the progress file (`final exam: FE2 set Q3,Q8,Q11+5 mixed`); with only a pasted `FE2:a/b@Qn` line, build the remaining b−(n−1) questions fresh from `weak=`, always including the Q1/Q2 equivalents if not yet asked.
- **Missed core question:** append `!Q1` / `!Q2` to the FE score (e.g. `FE:9/12@Q13!Q2`) and log its M-number, so a pasted line alone shows whether the core condition can still be met; with only a pasted line, target the failed-exam review from `weak=`.
- **Half-finished:** the file records `FE:9/12@Q13`; resume at the next unanswered question without re-asking answered ones and without the opening revisit (do it after).

## Mini quizzes (answers in bold)
### L1
1. Which swing points does a resistance trendline connect, and which does a support trendline connect? **Resistance: a swing high to a later swing high; support: a swing low to a later swing low; both extended right.**
2. A line has been touched exactly twice. Valid? **No: speculative/tentative; any two points can be joined; it needs a third independent test.** (M1)
3. EXAMPLE: price tested a line at bars 10, 11, 12 and 60. How many independent tests, and what's the verdict? **2 (10-12 is one cluster): speculative.** (M2, calc-count)
4. EXAMPLE: independent touches at bars 0, 10, 20 and 150. Largest gap, and what % of the line's span? **130 bars, about 86.7% of the 150-bar span: badly spaced dead air.** (M11, calc-gap)
5. Which timeframes does the course use for trendlines, and which does it avoid for macro mapping? **1H, 4H and 1D, mainly 4H and Daily; avoid 5m, 15m, 30m.** (M8)
### L2
1. Default anchor points: wicks or bodies, and why? **Wicks: they're the rotational extremes; cutting bodies manufactures touches.** (M3)
2. When may you cut through a wick? **Only one isolated anomalous ("scam") wick, e.g. a flash crash, through an otherwise clean multi-touch line whose body closed back inside.** (M10)
3. EXAMPLE: resistance line at 175, zone ±1. A candle's high is 178 and it closes at 174. Breakout? **No: a wick poke through the zone with the close back inside; wait for clear confirmation.** (M6, calc-break)
4. You're bullish a coin and can only get a rising line through two bodies and a mid-air pivot. What does the course say? **Don't force or bend a line to fit your bias; if it isn't organically there, there's no line.** (M7)
5. Price closes clearly above a descending resistance line. What do you do with the line, and why? **Keep it: broken resistance often flips into diagonal support on a pullback retest.** (M4)
### L3
1. Historical Case 1 (BTC 4H): where was Click 1, and what made the line projectable? **The macro swing low around $3,000; four evenly spaced bounce touches over months.**
2. Historical Case 2 (BTC 1H): describe the sequence after the line was drawn. **Three rejections confirmed resistance; price broke above; it pulled back to kiss the topside as new support, held, then expanded.** (M4)
3. Historical Case 3 (BTC Daily 2017): what made it a channel, and how did the upper line behave? **Support and resistance lines parallel; the upper line acted as a moving ceiling with sharp multi-week corrections after each touch.** (M14)
4. Historical Case 4 A (XZC, now Firo): the line from the first spike high was already broken. Fix? **Shift Click 1 to the secondary major peak to get an unbroken, active line touching several evenly spaced highs.** (M9)
5. Historical Case 4 B: why did downward-sloping support beat the flat line, and what pattern appeared? **Flat left a 160-bar gap with zero touches; the sloping line halved the gap (~80 bars) with 4 even touches, revealing a falling wedge.** (M5, M13)
### L4
1. Why does the course insist on screen time? **The rules take minutes; spotting the right anchors in seconds needs deliberate repetition.**
2. Which list do you work through, and how is it sorted? **Top 50-100 assets by 24h volume (CoinMarketCap/CoinGecko/exchange), ignoring bias; skip stablecoins.**
3. Which timeframes do you open each chart on? **Daily and 4H.** (M8)
4. Name the three checks on each chart. **(a) 3+ evenly spaced touches; (b) if the first anchor was violated, shift to the adjacent swing for a cleaner line; (c) parallel channel or converging falling/rising wedge?**
5. The daily target and duration, and the total that makes? **20-30 charts a day for two weeks = 280-420 charts.** (calc-drill)

## Final mastery exam (25)
1. (core; source Q1) Difference between a 2-touch and a 3-touch trendline, and the two additional factors that determine its strength? **A 2-touch line is speculative/tentative (any two points can be joined); at least 3 touches are needed to confirm. Strength also depends on (a) even spacing of touches (not clustered) and (b) duration/length: longer multi-month lines react far more violently when breached than 1-2 day lines.** (M1, M2, M12)
2. (core; source Q2) The rule for wicks vs bodies, and when is it acceptable to cut through a wick? **Primarily connect wicks, not bodies. Only exception: a single anomalous outlier ("scam") wick in an otherwise clean multi-touch line; cutting through it is fine.** (M3, M10)
3. (source Q3) Why keep a trendline on your chart after price breaks it (use the BTC 1H example)? **Broken trendlines frequently act as diagonal S/R flips; in the historical BTC 1H case, after three rejections and a break above, price pulled back to retest the topside of the broken line as support before a major rally.** (M4)
4. (source Q4) In the historical XZC Daily example, why reject horizontal support for downward-sloping support, and what pattern did it reveal? **Horizontal left a 160-bar gap with zero touches; the downward-sloping line halved the gap and captured 4 evenly spaced touches, revealing a bullish falling wedge rather than a bearish descending triangle.** (M5, M13)
5. (source Q5) Which timeframes should you use to map trendlines, and which avoid? **Primarily 4H and Daily (plus 1H for intraday structure); avoid 5m, 15m, 30m for big-picture mapping.** (M8)
6. EXAMPLE: price tested a line at bars 20, 21, 50, 51, 52 and 90. Independent tests, and is it valid on count? **3 (20-21 and 50-52 are clusters): valid on count.** (M2, calc-count)
7. Do the two anchor points count as touches? So what does a "3-touch line" need after you draw it? **Yes; one confirming independent test.** (M16)
8. EXAMPLE: independent touches at bars 0, 30, 60 and 200. Largest gap, % of span, and verdict? **140 bars = 70% of the 200-bar span (even gap ~66.7, ratio ~2.1): uneven, dead air.** (M11, calc-gap)
9. EXAMPLE: support through bar 10 @ 50 and bar 30 @ 60. Slope per bar, and the line's value at bar 90? **0.5 per bar; 90.** (calc-slope)
10. EXAMPLE: resistance through bar 0 @ 300 and bar 20 @ 280. Value at bar 45? **255.** (calc-slope)
11. EXAMPLE: support line at 80, zone ±0.5. Candle A: low 78, close 81. Candle B: low 77, close 78.5. Classify each. **A: wick poke, close back inside, not a breakdown; B: close beyond the zone, break candidate, wait for confirmation.** (M6, calc-break)
12. Golden rule 1 in one sentence, and what's the minimum "confirmation"? **Lines are zones, not lasers: a slight intrabar poke isn't a breakout; at minimum wait for a close beyond the zone.** (M6)
13. Give two signs someone is forcing a line to fit their bias. **Slicing through bodies; picking mid-air pivots that aren't swing points (also: redrawing until it agrees with the view).** (M7)
14. A line has three different wicks poking through it. Can you call them all "scam wicks"? **No: the exception is for one isolated outlier; several pokes mean the line is wrong.** (M10)
15. EXAMPLE: descending resistance through bar 0 @ 500 and bar 20 @ 480; a later swing high at bar 35 reaches 470. What does that tell you and what do you do? **The line is at 465 at bar 35, so it's already broken; shift Click 1 to the secondary major peak for an unbroken, active line.** (M9)
16. EXAMPLE: upper line slope −0.4/bar, lower line slope −0.4/bar. Shape? **Descending channel (parallel).** (M14, calc-class)
17. EXAMPLE: upper line 300 − 0.5x, lower line 250 − 0.2x. Shape, and where do the lines meet? **Falling wedge (both down, resistance steeper, converging); apex about bar 166.7.** (M13, calc-class)
18. How does a descending triangle differ from a falling wedge? **Triangle: flat support under falling resistance; wedge: support also falls, more shallowly, and the lines converge.** (M5, M13)
19. Historical Case 1 (BTC 4H): how was the line built, and why could it be projected forward? **Click 1 at the macro low around $3,000, Click 2 at the next higher low, ray extended; four evenly spaced touches over months made it a high-probability pullback zone.**
20. Historical Case 3: what did the 2017 channel's upper boundary do, and is the tool only for Daily charts? **A moving ceiling: each rally into it (3+ macro touches) was followed by a sharp multi-week correction; channels work fractally, so 1H/4H are fine for intraday.** (M14)
21. A 2-day trendline and a 4-month trendline both break. Which does the course expect to give the more violent move, and why? **The 4-month line: longer lines are structurally more powerful.** (M12)
22. You've found a textbook falling wedge with 4 clean touches. Is an upside breakout guaranteed? **No: it's a bullish-reversal tendency; a valid line raises the odds of a reaction, it doesn't guarantee one.** (M15)
23. Describe the Top-50 drill routine. **Top 50-100 by 24h volume ignoring bias (skip stablecoins); each on TradingView Daily and 4H; draw obvious swing lines and run the three checks; 20-30 charts a day for two weeks.**
24. EXAMPLE drill log: 22, 25, 30, 28, 20, 24 charts over six days. Total so far, and the course's two-week target range? **149 charts in 6 days; 280-420 charts over 14 days.** (calc-drill)
25. "My 15-minute trendline shows BTC's macro trend has broken." Course response? **Wrong tool: macro lines are mapped on 4H/Daily; 5m/15m/30m aren't for big-picture mapping.** (M8)
Fresh-numbers versions for retakes: Q6 via generator 1; Q8 gen 2; Q9/Q10 gen 3; Q11 gen 4; Q15 gen 5; Q16/Q17 gen 6; Q25 gen 7; Q3 gen 8; Q24 gen 9; concept Qs reworded.

## Drill homework and chart-review marking (long-running; marked only if submitted)
- **Top-50 drill log:** one entry per day: date, charts done, one line they kept and one they rejected (with the criterion that killed it). A day counts toward `hw=drill:<d>/14` if 20+ charts were done; totals in Python (gen 9). Check each session: days counted, total charts, and one sample chart run through the playbook's bring-your-own rubric. Honesty over volume: "rejected 18 of 25 lines for dead air" is a good log. Missed days don't reset the count; just continue.
- **Sample chart marking:** (a) anchors on wicks at real swing points; (b) independent touches counted correctly (gen 1); (c) spacing judged (gen 2); (d) 4H/Daily used; (e) any anomalous wick is a single isolated spike; (f) broken lines kept; (g) channel/wedge/triangle named from the slopes (gen 6). Pass = all items right or self-corrected on one hint.
- Marking is educational: comment on method against course rules. If the sample is a live chart or position, mark it as a chart review (playbook Boundaries: Chart review policy and format): no instruction to trade, hold, close or move a stop, no prediction of where a live line will hold or break, risk in R only, no money amounts, and end with the sign-off line word for word.
