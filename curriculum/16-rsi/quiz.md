# RSI quizzes and exam
Content is in course.md; the flow and saving rules are in tutor-playbook.md. Ask one question per turn. Save after every answer (score so far, `next: L<x> Q<n>` or `FE Q<n>`). All numbers are asserted in rsi_check.py; they are labelled EXAMPLE. Course charts are historical.

## Marking
- Mini quiz: 5 questions, pass = 4/5. Final exam: 25 questions, 1 mark each (half marks where shown), pass = 20/25 (80%) **and** all three core questions right: Q1 (the cross back inside), Q2 (all four divergence definitions) and Q3 (the failure-swing trigger point). They are must-pass because every other RSI tool is built on them.
- Accept answers in the learner's own words if they contain the bold key idea. For number answers, accept rounding to 1 decimal place; a correct method with an arithmetic slip gets half a mark plus a calc-tag. For failure swings accept "3 steps" or "4 steps" (course.md F1).
- After every answer: right/wrong, a one-line why, and log an M# (or calc-tag) if wrong. **Missed core question:** append `!Q1` / `!Q2` / `!Q3` to the FE score (e.g. `FE:9/12@Q13!Q2`) and log its M-number, so a pasted line alone shows the core condition has failed.

## Retake rule (mini quizzes)
On a fail: reteach each missed concept (one turn each, using its M-script and a new example), then retest **only the missed questions with fresh numbers or a fresh scenario** (use the playbook generators). Pass = all retaken questions right. If it is still wrong, reteach once more with a diagram and retest again; then move on, leaving the M# logged as a weak spot. A missed question without an M-number (e.g. L4 Q1, Q2, Q4, Q5) is logged as `L4-Qn` (e.g. `L4-Q2`), never as a new M-number. Recall questions about a historical chart (e.g. L4 Q2 BTC, Q4 ARK) can't take fresh numbers: retest them reworded, or as a fresh hypothetical scenario on the same idea. Record it as `L3:3/5>2/2`.

## Mini quizzes
**L1**
1. What does RSI measure, and between which limits? **The speed and change of price movement (momentum), from 0 to 100.**
2. Name one indicator the course says is NOT standard RSI. **Stochastic RSI, Stochastics or MACD.** (M7)
3. EXAMPLE: average gain 2, average loss 1. RSI? **RS = 2 → 66.67.** (calc-rsi; maths-anxious learners may answer "about 67" or skip to an idea question: "gains twice the losses: above or below 50?" **Above.**)
4. A trader switches from RSI 14 to RSI 7. What changes? **More sensitive: more overbought/oversold signals, more noise.** (M11)
5. Why can RSI be dangerous to fade in a parabolic bull run? **It can stay above 70 for weeks or months while price keeps rising.** (M2)
**L2**
1. Is the first touch of 71 a short signal? **No; wait for the cross back below 70.** (M1)
2. EXAMPLE RSI: 25, 21, 27, 29, 33. Which reading is the long trigger? **33 (bar 5), the first back above 30.**
3. Strong bear market per Murphy: which oversold line, and where is the trigger in 24, 19, 16, 18, 21? **20; the trigger is 21 (bar 5), the first back above 20.** (M12; half for one part)
4. State the 70/30 trend rule. **Uptrend → prioritise oversold >30 longs; downtrend → prioritise overbought <70 shorts.** (M3)
5. On the historical LTC/BTC 4H uptrend, which crosses worked? **Oversold >30 longs, riding to RSI peaks near 90.**
**L3**
1. On which timeframes does the 50 line work best, and why? **4H and Daily; lower timeframes whip across 50 and look like noise.** (M6)
2. EXAMPLE: 18 of 20 Daily RSI readings above 50. Regime by the Exercise 1 bar? **90%: bullish (>85%).** (calc-frac)
3. In an uptrend, what role does 50 play? **Dynamic support (pullbacks bounce off it).**
4. In the lecture's historical BTC chart, what did a deep breach of 50 toward 30 go with? **The biggest corrections, −30% to −43%; an observation from that chart, not a rule.** (M13)
5. RSI crosses up through 50 and immediately falls back to 46. Long per L3? **No; it didn't hold 50 as support.** (M17)
**L4**
1. Why can you draw trendlines on RSI? **It is a continuous line of closing values, like a line chart.**
2. In the historical BTC $12,000–$12,500 example, what did the break of the descending RSI trendline signal? **The bearish momentum regime was invalidated; price went to $15,300.**
3. EXAMPLE: RSI lower highs 70 (bar 1) and 62 (bar 5). Line value at bar 9, and is a reading of 57 there a break? **54.0; yes, 57 is above the line.** (calc-line)
4. ARK Daily (historical): what confirmed the breakdown? **RSI broke down through its ascending channel's lower line on the fifth touch.**
5. Price and RSI both coil in triangles; RSI breaks down. What does that suggest about a price breakdown? **It is likely genuine, not a fakeout.**
**L5**
1. (core idea) Price LL, RSI HL. Name and meaning. **Standard bullish: reversal up.** (M4)
2. Price LH, RSI HH. Name and meaning. **Hidden bearish: downtrend continuation.** (M4)
3. Which family warns of reversal and which signals continuation? **Standard = reversal; hidden = continuation.**
4. EXAMPLE lows 105, 102, 98, 101, 103, 100, 96, 99, 104; RSI at the swing lows 29 then 34. Which bars are the swing lows, and what type? **Bars 3 and 7; standard bullish.** (M5)
5. Historical BTC $18,000 top: which pattern, and which oscillators showed it? **Standard bearish: price HH while RSI, Momentum and the Ultimate Oscillator printed LH.**
**L6**
1. Who originated failure swings, and do they need price divergence? **Wilder; no, they are defined on RSI alone.** (M8)
2. Top failure swing: what is the fail point? **The reaction trough between the first overbought peak and the second, lower peak.**
3. (core idea) Where does the top failure swing trigger? **When RSI breaks below the fail point.** (M9)
4. EXAMPLE bottom: 30, 24, 19, 23, 31, 27, 22, 26, 29, 33. Trough 1, fail point, trough 2 and trigger bars? **3 (19), 5 (31), 7 (22), 10 (33).**
5. If the second RSI peak goes above the first, is it a top failure swing? **No; the second peak must fail to exceed the first.**
**L7**
1. Multi-day swing: which RSI timeframes? **Daily, 2-Day, 3-Day or Weekly.** (M14)
2. Scalper: may they use the 50 regime on 15m? **No; 50 regime stays on 4H/Daily.** (M6)
3. Name the four RSI parts of the A+ bullish example. **Standard bullish divergence at 30 + bottom failure swing + descending RSI trendline break + 50 reclaimed as support.** (M15; half for three)
4. Name two external price-action confluences the lecture pairs with an RSI bullish setup. **0.618 Fibonacci retracement, horizontal support (also trendlines/structure).**
5. Why combine tools instead of using one? **Single signals in isolation give false signals; stacked independent reasons are stronger.** (M10)

## Final mastery exam (25 questions; Q1–Q3 must be right; source questions marked S)
1. (core; S1) Why is shorting the moment RSI touches 70 (or buying at 30) a mistake, and what is the actual trigger? **RSI can stay overbought/oversold for long periods in strong trends. Trigger = the cross back inside: below 70 → short (or close longs); above 30 → long (or close shorts).** (M1)
2. (core; S4) Define price vs RSI for all four divergences, and reversal or continuation for each. **Standard bullish: price LL, RSI HL, reversal up. Standard bearish: price HH, RSI LH, reversal down. Hidden bullish: price HL, RSI LL, continuation up. Hidden bearish: price LH, RSI HH, continuation down.** (all four needed for the mark; M4)
3. (core; S5) Walk through a bottom failure swing and identify where the long triggers. **RSI below 30 → trough → bounce to a reaction peak (fail point) → second trough that fails to make a lower low → RSI breaks above the fail point = long trigger.** (M9)
4. (S2) How should the trend filter 70/30 crosses, and what adjustment does Murphy suggest? **Uptrend → oversold >30 buys, ignore/deprioritise counter-trend shorts; downtrend → overbought <70 sells, be very cautious with buys. Murphy: 80 in bull markets, 20 in bear markets.** (half for one part)
5. (S3) Three uses of the 50 line, and why 4H/Daily? **Consolidation; bullish vs bearish bias; dynamic S/R and correction depth. Lower timeframes whip across 50 constantly.** (half for two of three)
6. (S6) What did the historical ARK Daily chart show about drawing channels on RSI? **Repeated bounces off the lower RSI channel line; the break through it confirmed a structural breakdown, followed by a multi-month price decline.**
7. Who developed RSI, and what is the standard period? **J. Welles Wilder; 14.**
8. RSI 21 vs RSI 7 on the same chart: which has fewer, slower signals? **RSI 21 (smoother).** (M11)
9. EXAMPLE: average gain 0.8, average loss 0.4; the next close is −1.2 lower. New averages and RSI (14-period Wilder)? **0.7429 and 0.4571 → RSI 61.90.** (calc-rsi; maths-anxious may give the method with a calculator)
10. EXAMPLE: what RS corresponds to RSI 75? **3.** (calc-rsi)
11. Why did counter-trend long crosses fail in the historical ETH/BTC 4H downtrend? **Against the dominant downtrend; they stalled below 40 and got stopped out.** (M3)
12. EXAMPLE: 2 of 20 Daily RSI readings above 50. Regime? **10%: bearish (under 15%, the tutor's mirror of the >85% bar).** (calc-frac)
13. RSI keeps chopping across 50 for months, never reaching 70 or 30. What does it alert you to? **Consolidation; expansion (a range breakout) usually follows.**
14. EXAMPLE: price falls from 60,000 to 53,400 and RSI's pullback low is 55. Drawdown %, and which band of the lecture's BTC chart does it resemble? **−11.0%; RSI held above 50, so the shallow "50 held" case. Not a forecast for any other chart.** (calc-pct; M13)
15. RSI crosses above 50. What must happen before L3's long execution? **It must hold 50 as support (e.g. a pullback that stays above 50).** (M17)
16. EXAMPLE: RSI ascending trendline through 35 (bar 4) and 41 (bar 10). Its value at bar 16, and is a reading of 44 a breakdown? **47.0; yes.** (calc-line)
17. What is an RSI trendline break useful for, per L4? **Trend direction, early trend reversals, confirming price pattern breakouts/breakdowns.** (half for two)
18. Price HL, RSI LL inside a triangle. Type and expected direction? **Hidden bullish; upside breakout/continuation.** (M4)
19. You compare a price swing low with an RSI swing high to call a divergence. What is wrong? **Lows must be compared with lows (and highs with highs), at the same fractal swing candles.** (M5)
20. EXAMPLE top: 60, 71, 76, 72, 67, 69, 73, 70, 66, 61. Peak 1, fail point, peak 2 and trigger? **Bar 3 (76), bar 5 (67), bar 7 (73), bar 9 (66).**
21. Lesson 6 calls the top failure swing 4-step, the exam calls the bottom one 3-step. Which is right? **Same sequence either way: P1 → fail point → failed P2 → break of the fail point; the count is just labelling.**
22. A trader takes a 1H bearish divergence as the reason to exit a multi-month position. Problem? **Timeframe mismatch: use Daily–Weekly RSI for that horizon.** (M14)
23. EXAMPLE audit: OB/OS with-trend +2R, OB/OS against −1R, OB/OS with-trend −1R, hidden bullish with-trend +3R. Average R for OB/OS overall and for with-trend OB/OS? **0.0R and 0.5R.** (calc-R)
24. "RSI 45 on BTC means a 22% drop is coming." Respond as the course would. **The lecture's depth figures are one historical chart's observations, not predictions or rules.** (M13)
25. Scenario: "RSI is at 28, so I'm buying now; RSI alone is enough." Apply the course. **Wait for the cross back above 30 (M1); check the trend filter (M3); add RSI and price-action confluence (M10/M15).** (half for two of three)

## Failed exam
Below 20/25, or any of Q1–Q3 wrong: (1) list the missed questions by lesson and M#; (2) do a targeted review, one session reteaching those concepts with fresh generator problems; (3) retake with a **fresh exam**: the same 25 topics, new numbers for Q9, Q10, Q12, Q14, Q16, Q20, Q23 (playbook generators) and reworded scenarios elsewhere. Pass rules as above. Keep both scores (`FE:17/25>21/25`; a retake in progress is `FE:17/25>12/14@Q15`). A half-finished exam resumes at the next unanswered question (from the progress file or `@Q`), never restarting.

## Practical exercises: marking guidance
**Exercise 1, 50-midpoint audit** (TradingView RSI 14 with a 50 line; BTC/USD Daily, about 2 years back; historical). Three boxed regimes with start/end dates and a screenshot or description. Check (✓/✗): Bullish: most readings above 50 (Exercise 1's >85%; recompute the fraction in Python from fetched closes where possible) and 50 used as bounce support. Consolidation: RSI chopping across 50, roughly equal time each side, no sustained push to 70/30. Bearish: RSI lost 50 and rejected it as resistance. Pass: 3/3 (2/3 with a correct explanation of why the third was unclear). Common fails: a 1H window (M6), a regime judged from one spike, a "bullish" box with long stretches below 50. Values must come from the learner's platform or a feed, never invented; small platform differences are normal (course.md F8).
**Exercise 2, four divergences + one failure swing** (4H, 1D or 2D crypto chart; historical). Each example: the timeframe, the two price swing points and the two RSI values at those candles (or the five failure-swing points), plus a screenshot or description. Check: standard bullish (price LL, RSI HL); standard bearish (price HH, RSI LH); hidden bullish (price HL, RSI LL); hidden bearish (price LH, RSI HH); a top or bottom failure swing with P1/T1, the fail point, P2/T2 and the exact trigger bar where RSI crossed the fail point. Swing points must be 3-candle fractals and compared like with like (M5). Pass: 5/5 (4/5 with the fifth's error explained and fixed). Feedback is educational; for a current chart follow the playbook Chart review policy (review the closed candles, no buy/sell instruction, end with the sign-off).
