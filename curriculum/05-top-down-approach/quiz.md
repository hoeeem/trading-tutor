# Top-Down Approach quizzes and exam
Delivery: one question per turn; mark it, explain in 1–2 sentences, save progress after every answer (tutor-playbook.md format). All maths in Python first. Prices are historical 2022 examples. Maths-anxious learners may talk through steps and round units to 1 decimal (12.5, 16.7); mark method + answer.
**Pass marks:** mini quiz 4/5; final exam 20/25 (80%) **and** must-pass Q6 (Golden Goose sizing) and Q24 (journal audit) both right (e.g. 21/25 with Q6 wrong = not passed, logged `FE:21/25!Q6`). Record missed question numbers as you go (file `missed`, line `!Q6.Q9`).
**Retake rule (mini quiz):** reteach each missed concept (misconception script), then retest only the missed questions (the `miss=` list saved during the quiz, e.g. `cur=L2§quiz:Q5,got=3/4,miss=Q3`) with fresh numbers/scenarios (use playbook generators), saving `cur=L2§retake:Qn,got=..,miss=..` after each answer; log `L2: 3/5 → retake 2/2`. Fail the retake → reteach once more in a different way and retest; never block more than twice, then continue and keep the weak spot.
**Failed exam:** list missed questions (the saved `!` list) by lesson and M-number, run a targeted review session (one concept + fresh generator problem per missed area), then retake only the missed questions with fresh numbers plus 5 fresh mixed questions; log `FE:17/25,FE2:..`. Pass condition for FE2: ≥80% of the questions asked and the core Q6/Q24 equivalents right.
**Half-finished:** resume at the next unanswered question from `next:` / `cur=` (`quiz:Qn`, `retake:Qn`, `FE..@Qn`), keeping `got=`/`miss=`/`!` lists.

## Mini quizzes (answers in bold)
### L1
1. Define the top-down approach. **Synthesis of HTF and LTF to analyse and execute, so intraday moves are read in context.**
2. Weekly support + Daily bullish MSB; 1H breaking supports. Your read? **Bullish: the 1H drop delivers price into a Daily higher low.** (M1)
3. True/false: a 5m scalper can't profit without top-down. **False; it can work in isolation, but an HTF filter boosts win rate.** (M2)
4. Name two benefits of LTFs for an HTF swing trader. **Tighter invalidation, sharper timing, bigger size (any two).**
5. HTF or LTF: lower noise, slower signals, larger moves? **HTF.**
### L2
1. State the spine alignment rule. **Bullish LTF setups only at HTF support, bearish only at HTF resistance.** (M4)
2. Framework 2 starts on which timeframes? **M/W/D (HTF idea), executed with an LTF trigger.**
3. EXAMPLE: $100 risk, long 50, stop 48, target 62. R and units? **6R, 50 units** (risk 2; $100/2). Fresh-numbers version: generator 1.
4. Same idea with a wide stop: entry 50, stop 44, target 62. R and units? **2R, 16.67 units (16.7 accepted).** Compare: the tight stop gives 3× the R and 3× the units for the same $100. (M5)
5. If the tight-stop trade is stopped out, how much is lost? **$100, the same planned risk.** (M6)
### L3
1. Crypto Daily Open time? **00:00 UTC.**
2. Why do blind Daily Open crosses fail? **Every day has one; without HTF context it's coin-flip chop.** (M7)
3. At HTF resistance price spikes above the open then trades below it. Wick/body? **Upper wick formed; red body expansion phase.** (M8)
4. Describe the bullish pivot. **Flush below the open into HTF support (lower wick), absorption, reclaim/hold above the open → green body.**
5. Besides an HTF level, what other context can qualify a Daily Open pivot? **A clear Daily directional bias (e.g. strong bearish macro bias, or coiling under "cooked" resistance for a breakout).**
### L4 (after part B; Q1–2 test part A)
1. CS1: why did shorts fail on the left and work on the right? **Same setup; left was no man's land against an uptrend, right was after tapping 4310 Monthly resistance.** (M3, M13)
2. CS3: what was the entry trigger on the breakout day? **1H dip below the Daily Open into support, then reclaim.**
3. CS5: name two of the three LTF triggers at $19k. **Equal-lows SFP; intraday S/R flip; macro range reclaim (Weekly lower wick).**
4. CS6: after rejecting Weekly resistance, price falls to the origin shelf. Action per the course? **Don't buy it; wait for the break, short the backside retest.** (M9)
5. CHZ: stopped out on attempt 1. What next? **The level isn't dead; box the shelf that launched spike 2, wait for the break, short the backside retest.** (M11)
### L5
1. Why accept scratches/−1R at Weekly levels? **The first LTF impulse may not roll the market; tight stops cost occasional scratches.** (M12)
2. EXAMPLE: attempts −1R, 0R, +6R. Net? **+5R.**
3. How can top-down hurt a scalper? **Holding scalps for macro targets, round-tripping winners.** (M14)
4. How can it hurt a swing trader? **Over-optimising LTF entries, chopped/wicked out before the move.**
5. EXAMPLE: before 45% wins, +2R/−1R; after 40%, +3R/−1R. Keep it? **Before +0.35R, after +0.6R → yes, EV rose.**

## Final mastery exam (25; merges both source exams; Q1–Q5 and Q24 are the source's six questions; the first version's truncated Q6 is completed as Q24 from the second version)
1. Weekly support + Daily bullish MSB; next 48h the 15m/1H print lower lows and break shelves. Interpretation? **Don't chase shorts; the LTF bearish structure is the retracement delivering price into a Daily HL buy zone.**
2. Model 1 vs Model 2, and why Model 2 is the Golden Goose? **Model 1: HTF location filters LTF setups (bullish at support, bearish at resistance) to raise win rate. Model 2: HTF thesis, LTF trigger. Golden Goose = LTF risk (tight stop, bigger size for same $) + HTF reward = extreme R asymmetry.**
3. SPX 4H: why 3 failures on the left, 3 wins on the right? **Identical setup; left in no man's land against the uptrend; right after tapping 4310 Monthly resistance, which flipped order flow.**
4. Execute a bearish Daily Open pivot; why do context-free crosses lose? **Require HTF resistance or bearish bias; wait for the rally above the 00:00 UTC open into resistance (upper wick); short the rejection back below the open, using it as a ceiling (red body). Without HTF backing it's 50/50 chop.**
5. Origin shelf / backside (ETH $1,900, CHZ $0.28)? **Backtrack to the final shelf that launched the push; don't pick the top; wait for price back below the HTF level AND through the shelf; short the underside retest, stop above the high/engulfing candle; late entry still has ample R.**
6. EXAMPLE (core): $100 risk. HTF limit 100/stop 92/target 140 vs LTF 95/stop 93/target 140. R, units, notional each? **5R, 12.5u, $1,250 vs 22.5R, 50u, $4,750.**
7. Which timeframes are HTF and LTF in the course? **HTF: 1M/1W/1D; LTF: 4H, 1H, 15m, 5m, tick.**
8. Why do LTFs speed up learning for newer traders? **More setups, faster feedback, more journal data.**
9. A bullish 1H S/R flip prints in the middle of a Daily range. Course action? **No trade: no HTF context (no man's land).**
10. A bearish 15m SFP prints at Weekly support. Take it under spine alignment? **No.**
11. Where do you read the Daily Open on TradingView? **The O value in the OHLC readout of the current Daily candle (or a Daily Open indicator), then draw it on the intraday chart.**
12. Which Opens follow the same logic? **Weekly and Monthly Opens.**
13. Bullish pivot: what forms first and what next? **Lower wick (flush below the open), then green body after the reclaim.**
14. CS2: two HTF signals at $25k? **Daily SFP above the swing high and multi-drive momentum divergence.**
15. CS3: what made the Daily bias bullish? **Repeated pressing of "cooked" Daily resistance after reclaiming $1,200.**
16. CS4: why did the first-drop entry survive the second "kiss"? **Invalidation sat above the initial rejection high, which held.**
17. CS5: why treat sub-$19k as one bullish zone? **Weekly levels need room to wick/deviate on LTFs.**
18. CS5 dual benefit? **Higher LTF win rate AND a Weekly-sized move on a tight LTF risk box.**
19. ETH $1,400–1,440: why would a pure 1H trader have shorted the bottom? **Without context the dump looked like a breakdown; at macro support it failed and reclaimed for longs.**
20. CS7 LINK: name the three LTF short triggers. **1H SFP, 15m CDC (close above/close below), Daily Open drop.**
21. EXAMPLE: short backside 1,815, stop 1,925, target 1,500. R? **2.86R.**
22. "Wick City": what does it mean for stops? **HTF levels print multiple LTF spikes; a tight stop may be wicked; plan attempt 2.**
23. EXAMPLE: attempts −1R, −1R, +6R. Net? **+4R.**
24. (core) Two ways top-down can hurt expectancy, and how to verify? **(1) LTF scalper holds scalps for macro targets and round-trips; (2) HTF swing trader over-optimises on noisy LTFs and gets wicked out before the move. Verify by auditing journal data; keep it only if net EV rises.**
25. EXAMPLE: scalper 55% wins +1.2R/−1R vs, after adding HTF targets, 55% wins +0.4R/−1R. EVs and verdict? **+0.21R vs −0.23R: top-down (as applied) hurts; drop it for this style.**
Fresh-numbers versions for retakes: Q6/Q21/Q23/Q25 via playbook generators 1, 6, 4, 5.

## Exercise marking
- **A-Ex1:** setup defined precisely; HTF level on its native timeframe; every instance counted both sides (not cherry-picked); win rate and avg R computed for each side (check in Python); conclusion ties change to location. Pass = all five.
- **A-Ex2:** 5 touches; 00:00 UTC open plotted; each case labelled wick-first yes/no and body-phase yes/no; notes cases that failed (honesty > perfect pattern). Pass = 5 labelled cases with a summary count.
- **B-Ex1:** genuine HTF range high with a wick above; shelf box is the last consolidation before the push; break candle identified; stop above spike high (correct side); target at opposing Daily support; R computed in Python. Pass = all present, R correct.
- **B-Ex2:** 10 daily log lines; mid-range days logged "No Trade — No HTF Context"; phase sequence noted on HTF-level days. Observation only; feedback each session; mark at day 10.
Marking is educational: comment on method against course rules, never on whether to trade.
