# Overthrow For Stop Losses quizzes and exam
Delivery: one question per turn; don't reveal the answer until they reply; mark it, explain in 1–2 sentences using the tutor-playbook.md misconception script (M-number), save progress after every answer (playbook format). All maths in Python first (ot_calc.py, or the course formula sheet if it is missing); recompute if the learner's inputs differ. Case studies are historical examples with no prices; every number here is EXAMPLE. Maths-anxious learners may talk through steps; mark method + answer; a decimal-heavy EXAMPLE (L3 Q2, Q5) may be swapped for the same question with whole numbers from the matching generator, scored the same. Mini quizzes are **[Tutor]** material; final exam Q1–Q6 are the course's own mastery questions (adapted); the rest are [Tutor] questions on L1–L4.

## Marking rules
- Numbers: accept equivalent forms and sensible rounding (2.18 ≈ "about 2.2"). A short's R given as a positive "2R" for a winner is correct; a winning short stated as −2R is `calc-sign`. A stop on the wrong side of entry is `calc-side`.
- Ambiguous answers: one clarifying question before marking. Multi-part questions: 1 mark only if every part is right, 0.5 if at least half. Concept answers: mark the bolded key idea, not wording. Score first attempts only.
- **Pass marks:** mini quiz 4/5; final exam 20/25 (80%) **and** must-pass core Q3 (four ingredients + direction) and Q4 (Furthermost vs Thrust placement) both right.
- **Retake rule (mini quiz):** below 4/5, reteach each missed concept (one turn each, new picture/example), then retest only the missed questions with fresh numbers (playbook generators) or reworded concept questions; log `L3: 3/5 → retake 2/2` (paste-back `L3:3/5>2/2`). Miss again → reteach once more differently and retest once; then move on keeping the weak spot. Never block more than twice.
- **Failed exam:** list missed questions by lesson and M-number; targeted review session (one concept + fresh generator problem per missed area); then retake only the missed questions with fresh numbers/rewording; log `FE:17/25,FE2:6/8`. FE2 pass: ≥80% of the questions asked and Q3/Q4 equivalents right (if Q3/Q4 were right first time, include a reworded version of each anyway). Fail FE2 → one more review and FE3 the same way; then keep practising in the Ongoing stage.
- **Missed core question:** append `!Q3` / `!Q4` to the FE score (e.g. `FE:9/12@Q13!Q4`) and log its M-number, so a pasted line alone shows whether the core condition can still be met; with only a pasted line, target the failed-exam review from `weak=`.
- **Half-finished:** the file records `FE:9/12@Q13` plus the missed question numbers (playbook progress file, used for the failed-exam review); resume at the next unanswered question without re-asking answered ones and without the opening revisit (do it after).

## Mini quizzes (answers in bold)
### L1
1. Name the two branches every valid setup needs. **Branch 1: does the structure qualify? Branch 2: can I objectively define risk (an invalidation where I'm definitively wrong)?** (M11)
2. A world-class level offers no logical stop. What's completely correct, and how can an overthrow help? **Skip or wait; an overthrow creates a built-in invalidation extreme once price falls back inside.** (M11)
3. Proven resistance: a close above, then a close back below. Washed level? What is a truly washed level? **No: an overthrow; washed = sustained chop on the line, through it both ways, without swinging away.** (M1)
4. Name the four options when a level lacks pre-trade risk. **Wait for an overthrow; miss the trade; discretionary LTF entry; enter on the break of the next structure (FTA, Level B) with the stop above the rejection high at Level A.**
5. EXAMPLE Option 4: rejection high at Level A 64.6, buffer 0.4, short at the break of Level B 60, target 54. Stop, risk and R:R? **Stop 65, risk 5, R:R 1.2.** (M16, calc-rr)
### L2
1. Define an overthrow. **Price exceeds the boundary of a technical structure and then falls back within it.**
2. Put the four ingredients in order. **Clear boundary; close through it (ideally impulsive); stays close/stalls; closes back within (ideally impulsive).** (M8)
3. Price closes below support, then later closes back above. Which direction does the course trade? **Long: a downward overthrow traps sellers.** (M2)
4. Must Ingredient 4 come on the very next candle? **No: it can take several candles; next-candle is the CDC special case.** (M12)
5. A breakout buyer is offside. Name their three choices, and why the first two fuel the move. **Close now (puke), take the full stop-out/liquidation, or hope for breakeven; closing a long is a sell, often a panicked market order or triggered stop.**
### L3
1. EXAMPLE short: resistance 200, Overthrow Portion high 214, thrust-candle high 206, buffer 1, entry 196. Both stops and distances? **Furthermost 215 (19); Thrust 207 (11).** (M9, calc-dist)
2. EXAMPLE long: Overthrow Portion low 1.82, thrust-candle low 1.91, buffer 0.02, entry 2.05. Both stops and distances? **Furthermost 1.80 (0.25); Thrust 1.89 (0.16).** (calc-dist)
3. What is the Thrust Candle prerequisite, and the flat-top trap? **A genuinely large, impulsive (ideally engulfing) reclaim candle ("if you squint, it isn't"); a tiny/flat-top one puts the stop at resistance, so a retest very likely wicks it out.** (M4, M3)
4. Which model for a market that routinely retests overthrown levels (historical Swissy), and which for a momentum market with a giant reclaim bar (historical XRP)? **Furthermost for the retesting market; Thrust for the momentum one.** (M15)
5. EXAMPLE blank-chart audit: resistance band 1.0705–1.0720, thrust high 1.0712, buffer 0.0005; highs 1 and 2 candles back 1.0714 and 1.0731. Thrust stop, inside? Fix? **1.0717, inside the band; 1 back gives 1.0719 (still inside), 2 back gives 1.0736 (clean air): use 1.0736 or widen to Furthermost.** (M3)
### L4
1. State the HTF golden rule. **Expect false breakouts in a downtrend and false breakdowns in an uptrend.** (M5)
2. Why does an impulsive return matter? **Trapped traders are suddenly deep offside with no time to react, so they panic-exit with market orders; a meander lets them out at breakeven.** (M13)
3. Why prefer popular, crowded structures? **More traders join the false break, so more forced unwinding fuels the move.** (M14)
4. EXAMPLE: resistance 80; excursion high 100 vs 82; short entry 78, buffer 0.5, target 69. Excursion %, Furthermost distance and R:R for each? **100: 25%, 22.5, R:R 0.4; 82: 2.5%, 4.5, R:R 2.0.** (M6, calc-pct)
5. Historical ETH/USD Daily: why did that overthrow align with Enhancer 1? **Structure had already made a bearish lower low; the relief rally spiked above resistance (and the PDH) and closed back below, so a false breakout in a downtrend.** (M5)

## Final mastery exam (25)
1. (source Q1) The two branches, and how an overthrow solves a missing Branch 2. **Structure qualifies; risk can be objectively defined. Waiting for an overthrow lets the market create an invalidation extreme once price is back inside.** (M11)
2. (source Q2) Overthrow vs washed level. **Proven level broken both ways = overthrow trapping breakout traders and restoring the level; washed = sustained loss of sensitivity, chop through the line without swinging away.** (M1)
3. (**core**; source Q3) The four chronological ingredients and the trade direction. **Boundary; close through (ideally impulsive); stays close/stalls; closes back within (ideally impulsive). Short an upward overthrow, long a downward one.** (M2, M8)
4. (**core**; source Q4) Furthermost Deviation vs Thrust Candle: placement and when each is preferred. **Furthermost: just beyond the absolute extreme of the whole Overthrow Portion; wider, preferred where markets retest (Swissy) or the reclaim candle is small. Thrust: just beyond the high (short) / low (long) of the candle that closed back inside; tighter, better R:R, preferred in momentum markets (XRP) or on a giant engulfing reclaim after an SFP (EUR/USD 4H).** (M9, M15)
5. (source Q5) The flat-top trap and the blank-chart fix. **A small/flat-top reclaim candle puts the thrust stop at the level, so a normal retest wicks it out; plot only the stop line, and if it's inside S/R step back 1–2 candles or widen to Furthermost.** (M3, M4)
6. (source Q6) Why prefer tight overthrows? **The Furthermost stop stays actionable and price is clearly reacting to your level; a wide excursion makes the stop absurd and hints at another structure.** (M6)
7. What did the "95-100%" thought experiment show? **If the textbook flip rule worked that reliably, losing would be almost impossible; markets are messy, so first-pass failures are normal (it is not a statistic).**
8. Option 4: entry and stop. **Enter on the break of the next closest structure (Level B / FTA); stop above the rejection high at Level A (mirror for longs).** (M16)
9. Can a moving average or Ichimoku cloud be overthrown? Any caveat? **Yes, any boundary; they move every candle, so the boundary drifts.**
10. Price wicks above resistance and closes back below on the same candle. Has Ingredient 2 happened? **No (tutor convention): Ingredient 2 needs a close beyond; that's an SFP.** (M8)
11. Price is back toward the level but no candle has closed back inside. Enter now? **No: wait for Ingredient 4, the close back within.** (M7)
12. EXAMPLE short: Overthrow Portion high 214, thrust high 206, buffer 1, entry 196. Both stops and distances. **215 (19); 207 (11).** (calc-dist)
13. EXAMPLE long: Portion low 1.82, thrust low 1.91, buffer 0.02, entry 2.05. Both stops. **1.80; 1.89.** (calc-side)
14. EXAMPLE short entry 400, target 360; Furthermost stop 420 vs Thrust stop 410. R:R each, and the Thrust position's size for the same 1R? **2.0 vs 4.0; 2× the size.** (calc-rr, calc-size)
15. EXAMPLE short: entry 300, stop 312, exit 276. Signed R, and R if exited at 306? **+2R; −0.5R.** (calc-sign)
16. EXAMPLE long: entry 40, Thrust stop 38, exit 46. R? **+3R.** (calc-R)
17. EXAMPLE long: entry 25, target 31; Thrust stop 23.5 vs Furthermost stop 22. R:R each? **4.0 vs 2.0.** (calc-rr)
18. EXAMPLE: band 1.0705–1.0720, thrust high 1.0712, buffer 0.0005; earlier highs 1.0714, 1.0731. Where does the audited stop go? **1.0736 (two candles back); 1.0717 and 1.0719 sit inside the band.** (M3)
19. Small doji-like candle closes back inside after a long fight above resistance. Thrust stop? **No: not a thrust candle; use Furthermost or step back.** (M4)
20. Which overthrows does the HTF golden rule favour in an uptrend? **False breakdowns (downward overthrows) → longs.** (M5)
21. Price meanders back inside over many days. Why weaker? **No panic: trapped traders exit at breakeven, so no rush of forced market orders.** (M13)
22. EXAMPLE: resistance 80, excursion high 100, short entry 78, buffer 0.5, target 69. Excursion %, stop and R:R; verdict? **25%, stop 100.5, R:R 0.4: unactionable, likely another structure.** (M6, calc-pct)
23. Does a high-scoring overthrow guarantee the reversal or that the Furthermost stop holds? **No: enhancers raise probability; stops can be hit or slip.** (M10)
24. EXAMPLE altcoin short: entry 0.62, Thrust stop 0.655, target 0.55. Distance and R:R? **0.035; 2.0.** (calc-dist, calc-rr)
25. Why does a CDC relate to an overthrow? **A CDC is an overthrow whose Ingredient 4 lands on the very next candle; the same two stop models apply.** (M12)
Fresh-numbers versions for retakes: Q12–Q13 via generator 1; Q15–Q16 gen 2; Q14/Q17/Q24 gen 3; Q18 gens 4–5; Q10/Q11 gen 6; Q19 gen 7; Q22 gen 8; Q8 Option 4 drill; concept Qs reworded.

## Exercise marking (both optional; marked only if submitted)
- **Ex1 Mapping lab (4 setups: 2 horizontal, 2 trendline with ≥3 prior touches; Daily or 4H; BTC/USD, ETH/USD, EUR/USD):** per setup (a) boundary named and proven (touches counted); (b) Ingredient 2 close and Ingredient 4 close identified on closes, in order; (c) Overthrow Portion boxed from the I2 close to the I4 close; (d) Furthermost stop beyond the portion's absolute extreme; (e) Thrust stop beyond the reclaim candle's high/low, with an honest call on whether it is a genuine thrust; (f) direction opposite the overthrow. Check any stated distances or R in Python (e.g. entry 98, stop 102, exit 90 → +2R). Count a setup when (a)–(f) are right; log `Ex1:n/4`.
- **Ex2 Blank-chart audit (the same 4):** per setup (a) all drawings hidden, only the thrust stop line shown; (b) honest yes/no on whether it sits inside S/R; (c) if inside, stepped 1–2 candles back to clean air or widened to Furthermost, with the new stop and distance computed in Python. Count a setup when (a)–(c) are done; log `Ex2:n/4`. A "yes, it was inside" finding is a good result, not a failure.
Marking is educational: comment on method against course rules, never on whether to trade or how to manage a live position; R only, never money.
