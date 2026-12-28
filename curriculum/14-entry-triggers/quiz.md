# Entry Triggers quizzes and exam
Content is in course.md; the flow and saving rules are in tutor-playbook.md. Ask one question per turn. Save after every answer (score so far, `next: L<x> Q<n>` or `FE Q<n>`). All numbers are asserted in ett_check.py; they are labelled EXAMPLE. Course prices are historical.

## Marking
- Mini quiz: 5 questions, pass = 4/5. Final exam: 25 questions, 1 mark each (half marks where shown), pass = 20/25 (80%) **and** Q1 (the sliding scale) correct. That is the must-pass question because the whole course hangs on it.
- Accept answers in the learner's own words if they contain the bold key idea. For number answers, accept rounding to 1 decimal place; a correct method with an arithmetic slip gets half a mark plus a calc-tag.
- After every answer: right/wrong, a one-line why, and log an M# (or calc-tag) if wrong.

## Retake rule (mini quizzes)
On a fail: reteach each missed concept (one turn each, using its M-script and a new example), then retest **only the missed questions with fresh numbers or a fresh scenario** (use the playbook generators). Pass = all retaken questions right. If it is still wrong, reteach once more with a diagram and retest again; then move on, leaving the M# logged as a weak spot. Record it as `L2:3/5>2/2` (a second retest adds another step, e.g. `L2:3/5>1/2>2/2`).

## Mini quizzes
**L1**
1. Name the five questions a complete trading plan answers, in order. **Setup, entry location & trigger, invalidation, target, position size.** (half mark for all five in the wrong order)
2. A trader keeps chasing green candles and blames psychology. What does Cred say is usually the real cause? **Disorganisation: no written, unambiguous entry/exit rule.** (M1)
3. Define an entry trigger. **The specific conditions under which a trade idea becomes an active position (how you go from observer to participant).**
4. What does the "squiggle" arrow on a support box leave out? **What happens inside the box: limit at the top, ladder, close, or wick-buying, i.e. how you get in.** (M2)
5. Name any four of the 5 criteria of a valid trigger. **Clearly identifiable; consistent & replicable; easy to track & journal; proximate to the idea; non-emotional.** (M4 if they miss proximity)
**L2**
1. State the fundamental law. **More confirmation → worse price; less confirmation → better price. No free lunch.** (M8)
2. Which trigger uses a resting limit order directly on the level? **Outright Price (T1).**
3. Which trigger suits range-bound markets and multi-touch levels? **Deviation (T3).** (M3)
4. Which trigger is for narrowing a 5–20% wide HTF zone? **Low-Timeframe Fractal (T6).**
5. Which trigger is marked "experienced traders only", and for what kind of level? **Break in Structure (T4); okay-ish / uncertain levels, e.g. a 50/50 range midpoint.**
**L3**
1. Give two pros and two cons of Outright Price. **Pros: control of the fill price + maker fees; no last-second cancelling. Cons: no/partial fills; misses deeper wicks; the stop is less obvious; you're filled before you see the reaction.** (half for one of each)
2. EXAMPLE: support 50, your fill 47. Discount? **6.0%.** (calc-pct)
3. EXAMPLE: support 50, stop 45, target 65. R at 50 and at 47? **3.0R vs 9.0R.** (calc-RR)
4. State the bandwidth rule. **5–15% only on violent liquidation-driven Weekly/Daily flushes into major levels; 0.5–2% on normal 1H/4H structure. Beyond it, the thesis is wrong; stop averaging.** (M5)
5. Price spikes above range high 100 to 106 and is still at 104. Deviation? And once it's confirmed, where is the stop? **Not yet (M6). Once it closes back below 100, the stop goes above 106, the extreme (M7).**
**L4**
1. Give the three reasons BOS is Cred's least favourite. **Poor signal-to-noise (chop), late/detached momentum entries (a third to half of the move gone), misses swift V-reactions.** (half for two)
2. What does "native timeframe" mean for T5? **The close is on the same timeframe as the level (a Daily close for a Daily level).**
3. EXAMPLE: resistance 100, stop 103, target 50. Rejection closes at 75 vs at 95: R each? Which does Cred prefer? **0.89R vs 5.62R; the close near the level (the far one often retraces to fill the wick).** (M9)
4. Why use T6 on a 20%-wide Weekly box? **You avoid spraying limits across the box / big drawdown and wide stops; an LTF setup inside the box gives a precise entry and tight stop while targeting Weekly levels.**
5. Pair each zone with an execution chart: Monthly, Weekly, 4H. **Weekly/Daily; Daily/3D/12H; 1H/15m.** (M10)
**L5**
1. Are triggers mutually exclusive? Give one way to combine them and one way to chain them. **No. Combine: after a deviation confirms, 50% market on the close + 50% limit at the level, same stop. Chain: a T1 stop-out that closes back above becomes a T3 re-entry.** (M11)
2. EXAMPLE: support 200, deviation low 196 (stop), reclaim close 205, target 230. R at 205, at 200, and for the 50/50 average? **2.78R; 7.5R; average 202.5 → 4.23R.** (calc-avg)
3. Your T1 limit at support stopped you out, and the next Daily closes back above support. What now? **It has become a deviation (T3): re-enter (market on the reclaim or limit on the retest), stop at the low.**
4. Which two triggers should a developing trader start with, and why not T4? **T1 and T5 (objective, trackable). T4/5-minute fractals need screen time to filter chop.** (M12)
5. What is "confirmation cowardice", and what does the market pay you for? **Hiding behind "waiting for confirmation" out of fear of losing; the market pays for bearing uncertainty / putting on risk.** (M14)

## Final mastery exam (25 questions; Q1 must be right; source questions marked S)
1. State the Confirmation vs Price sliding scale and give one cost of extra confirmation. **More confirmation = worse price (less = better); costs: worse R, detached entries, or missing V-reactions.** (must-pass)
2. (S1) Why do most traders pull limits at the last second or chase in no man's land, and why do psychology books usually fail to fix it? **Disorganisation, i.e. the lack of a written plan/trigger rule set. Without mechanical rules they panic; fixing the procedure fixes the "psychology".**
3. (S2) The two ingredients of a deviation, and how Cred chooses market vs limit. **Excess + re-acceptance inside. Fast engulfing reclaim → market on the close; slow/rounded → limit at the reclaimed level.** (half for one part)
4. (S3) What is the Bailout Cushion, and what is the greatest danger of going too far with wick entries? **If support breaks and is retested from below, the discounted entry is in profit at the level, so you can scratch it. Danger: not scaling the bandwidth and averaging into a runaway breakout (e.g. a $1,390 "resistance" short at $1,500).** (half for one part)
5. (S4) Why is BOS Cred's least favourite trigger, and what is the sliding scale? **Low signal-to-noise, misses V-reversals, chases after 30–50% of the move; plus the law as in Q1.**
6. (S5) Why should a T5 confirming candle close near the level? **Far closes often retrace to fill the wick, so chasing gives a poor price and R; tight closes keep the stop tight.**
7. (S6) How does T6 solve a 15–20% wide Weekly box, and what is the proportionality rule? **Wait for price to enter the box, drop to a lower timeframe, take a self-contained LTF setup with a tight stop and Weekly targets. Rule: Monthly→Weekly/Daily, Weekly→Daily/3D/12H, 4H→1H/15m; never Weekly→1m.** (half for one part)
8. Which of the five plan questions is the entry trigger? **Q2, entry location & trigger.**
9. Criterion 4 says the trigger must be proximate. EXAMPLE: you want $20k support; your trigger fires at $23k. How far is that from the level, in %? **15%.** (calc-pct)
10. Name the order type and location for Outright Price. **A resting limit (maker) order, on the level.**
11. Best context for T1? **The first/best test of fresh, obvious HTF levels, especially rounded retests with time and space.** (M3)
12. EXAMPLE: resistance 2,000; your short fills at 2,030. Premium? **1.5%.**
13. EXAMPLE: support 100, stop 90, target 130, wick fill 95. R at 100 and at 95, and the size multiple at equal risk? **3.0R, 7.0R, 2×.**
14. A trader bids 25% below a 4H support "for a better wick". Problem? **It breaks the bandwidth (0.5–2% intraday): either no fill on clean bounces or averaging into a broken level.** (M5)
15. While price trades above resistance, is it a deviation? **No; only once it closes back inside.** (M6)
16. Where does the stop go on a deviation trade, and why is it reliable? **Beyond the extreme of the failed breakout/breakdown; genuine structures rarely double-deviate (Cred: "nine times out of ten").**
17. Why does a deviation create fuel? **The breakout buyers are trapped underwater and exit, and shorts step in, so the selling compounds (mirror for longs).**
18. On the historical S&P $3,630–$3,680 deviation, what happened to the limit order and to the Daily-close entry? **The limit at the level never filled (the rally left); the Daily close above the range low caught the impulse with almost no drawdown.**
19. EXAMPLE short deviation: resistance 80, excess high 84 (stop), close back at 78, target 70. R for a market entry at 78 vs a limit at 80? **1.33R vs 2.5R.** (calc-RR)
20. When would an experienced trader still use BOS? **At a mediocre/uncertain level (e.g. a 50/50 range midpoint, no bias), or to avoid being run over by news blitzing through a level.**
21. EXAMPLE: resistance 1,460, stop 1,500, target 1,300. A BOS entry after a third of the move is at 1,406.67. R at the level vs at the BOS entry? **4.0R vs 1.14R.**
22. A Weekly zone trader opens the 1-minute chart to find entries. Which rule do they break, and what should they use? **Proportionality: use Daily/3D/12H.** (M10)
23. EXAMPLE split: support 100, deviation low 94, reclaim close 103, target 115. The average if both fill and its R; R if only the market half fills? **101.5 → 1.8R; half size at 1.33R.**
24. In Exercise 2's audit, define fill rate, win rate and average R. **Filled ÷ planned; winners ÷ filled; sum of realised R ÷ filled trades.**
25. Scenario: a beginner on a multi-touch range low says "I'll wait for a 5-minute BOS, and if I miss it, fine, safer that way." Apply the course. **Beginners → T1/T5, not 5-minute BOS (M12); a multi-touch range level suits a deviation (T3); "safer" ignores the sliding-scale cost / confirmation cowardice (M8/M14).** (half for two of three)

## Failed exam
Below 20/25, or Q1 wrong: (1) list the missed questions by lesson and M#; (2) do a targeted review, one session reteaching those concepts with fresh generator problems; (3) retake with a **fresh exam**: the same 25 topics, new numbers for Q9, Q12, Q13, Q19, Q21, Q23 (playbook generators) and reworded scenarios elsewhere. Pass rules as above. Keep both scores (`FE:17/25>21/25`). A half-finished exam resumes at the next unanswered question (from the progress file or `@Q`), never restarting.

## Practical exercises: marking guidance
**Exercise 1, 6-Trigger Scavenger Hunt** (BTC/ETH/SOL on TradingView; historical). For each trigger: the date, the level and its timeframe, the entry price, the stop and a screenshot or description. Check (✓/✗):
T1: a fresh multi-month rounded retest of a Daily/Weekly level that filled at the line. T2: a liquidation flush into Weekly support with the fill 4–10% below the body line (recompute the % in Python). T3: an excess and a close back inside a range edge, with the confirming candle marked and the stop at the extreme (M6/M7). T4: an HTF resistance touch with 1H LH+LL inside the level. T5: a Weekly/Daily rejection closing near the level, not ~30% away. T6: a ≥10% Weekly box with a Daily (or 4H, F7) setup inside it.
Where possible, recompute from fetched klines (playbook Live data); prices must come from a feed, never invented. Pass: 6/6 valid (5/6 with a correct explanation of why the sixth is hard to find). Common fails: an intraday "deviation" with no close back inside, T5 closes far from the level, T6 on a 1-minute chart.
**Exercise 2, Last-20-Trades Audit.** A table of 20 trades: trigger (1–6), planned price, filled? (y/n), realised R. Check: (1) every trade is tagged with one trigger (or a combo noted, e.g. "3+1"); (2) fill rate, win rate and average R per trigger computed correctly (recompute in Python; use G8's definitions; unfilled trades count only in the fill rate); (3) a conclusion on whether they're over-confirming (T4 low average R/late) or running blind limits on non-fresh levels (T1 low win rate); (4) one rule change. No P&L amounts or account sizes, only R. Pass: correct stats + a reasoned conclusion. Learners with fewer than 20 trades: use what they have plus paper trades, and continue in the Ongoing stage. Feedback is educational; never say whether to trade any level. End the marking feedback on either exercise (it reviews the learner's own charts or trades) with the playbook sign-off line, word for word.
