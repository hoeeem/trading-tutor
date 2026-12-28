# Trade Management quizzes and exam
Delivery: one question per turn; don't reveal the answer until they reply; mark it, explain in 1–2 sentences using the tutor-playbook.md misconception script (M-number), save progress after every answer (playbook format). All maths in Python first (tm_calc.py, or the course formula sheet if it is missing); recompute if the learner's inputs differ. Prices are historical examples; extra numbers are EXAMPLE; time-window candle counts are [Tutor] EXAMPLE values. Maths-anxious learners may talk through steps; mark method + answer. Mini quizzes are **[Tutor]** material; final exam Q1–Q2 are the course's own mastery questions (source Q5–Q6), adapted.
## Marking rules
- Numbers: accept equivalent forms and sensible rounding (0.14R ≈ "about a seventh of R"; 87.5% ≈ "about 88%"). For evolved R the answer must use the stated stop; a different denominator is `calc-evR`.
- Ambiguous answers: one clarifying question before marking. Multi-part questions: 1 mark only if every part is right, 0.5 if at least half. Concept answers: mark the bolded key idea, not wording. Score first attempts only.
- **Pass marks:** mini quiz 4/5; final exam 20/25 (80%) **and** must-pass core Q1 (managing both sides) and Q2 (time-based management) both right.
- **Retake rule (mini quiz):** below 4/5, reteach each missed concept (one turn each, new picture/example), then retest only the missed questions with fresh numbers (playbook generators) or reworded concept questions; log `L3: 3/5 → retake 2/2`. Miss again → reteach once more differently and retest once; then move on keeping the weak spot. Never block more than twice.
- **Failed exam:** list missed questions by lesson and M-number; targeted review session (one concept + fresh generator problem per missed area); then retake only the missed questions with fresh numbers/rewording plus 5 fresh mixed questions; log `FE:17/25,FE2:..`. FE2 pass: ≥80% of questions asked and the Q1/Q2 equivalents right.
- **Half-finished:** the file records `FE:9/12@Q13`; resume at the next unanswered question without re-asking answered ones and without the opening revisit (do it after).

## Mini quizzes (answers in bold)
### L1
1. Define trade management. **Every decision made between opening a position and fully closing it.** (M1)
2. Why can a brilliant chartist still lose money? **They sabotage live positions between entry and exit.** (M1)
3. Describe the Step 1 audit. **Compare net R of past trades as managed vs left set-and-forget to hit the original stop or target.** (M2)
4. EXAMPLE audit (actual, set-and-forget R): (+0.5, +2), (−1, −1), (+0.8, +2), (−1, −1), (+0.6, −1). Totals and verdict? **Managed −0.1R vs set-and-forget +1.0R → interventions are costing you.** (calc-eq)
5. What is the Dead Zone and what do you do there? **The post-entry middle space between entry, stop and management FTA with no trigger; sit on your hands, turn off the P&L, wait for an FTA or invalidation.** (M3)
### L2
1. What question does the "courtroom lawyer" keep asking? **Are price developments since entry aligned with what should happen if my thesis is right?**
2. Weekly trade: which timeframes do you monitor? **Weekly plus Daily.** (M4)
3. Why not manage a Daily trade on the 1-minute chart? **You fake yourself out on noise; use the entry timeframe plus one below.** (M4)
4. At historical $6,150, name two pieces of evidence that the short was wrong. **Any two: 1H close above, pullback test from above holding, bullish hammer, swept local high without dropping back, half a day of consecutive 1H closes above.**
5. At historical $6,700 price poked above for one candle. Why was holding right? **It closed straight back below and every retest closed below: full alignment, so no tampering.** (M5)
### L3
1. What is asymmetric intervention? **Hyper-managing winners while passively eating full −1R on losers despite clear evidence.** (M6)
2. EXAMPLE: winners +0.5, +0.8, +0.6 and three −1R losers. Total? Total with losers cut at −0.3R? **−1.1R; +1.0R.** (calc-eq)
3. Name the three cut-before-stop scenarios. **Resistance flipped to support; faded impulse with no counter-party; weak bounce off support then bodies closing below.**
4. Bought support, weak bounce, bodies now closing below, wick low not yet swept. Course response? **Cut: bodies accepting below support are the evidence; don't wait for the wick extreme.** (M8)
5. EXAMPLE: 5 of your last 10 losers showed early evidence; cut at −0.4R. R saved? **5 × 0.6 = 3.0R.** (calc-saved)
### L4
1. State the time rule. **If you're not seeing what you expect WHEN you should, that itself is an exit signal.** (M9)
2. Trapped-trader setup: expected behaviour and red flag? **Fast rejection; lingering near the level lets trapped traders escape and shifts odds to a genuine breakout.** (M10)
3. Momentum breakout: expected behaviour and red flag? **Immediate follow-through; stalling on the line = absorption.** (M10)
4. S/R fade: red flag? **Price hugging the ceiling with tight consolidation / higher lows into it: supply exhausting.** (M10)
5. Historical $7,070 short: what happened and why was the scratch right? **Price lingered in/above the box for hours and made a local higher high instead of rejecting; the window expired, Cred scratched just before a run past 7,300.**
### L5
1. Trending market: exit tool and caveat? **Trail beneath confirmed higher lows; beware shakeout wicks under obvious swing lows.** (M11)
2. Ranging market: exit tool and why? **Fixed TP at the opposing boundary; a trail lets price mean-revert to entry.** (M11)
3. EXAMPLE: 2R trade, 20-point stop, 40-point target, +35 thrust, no structure. % of target, open R, evolved R with stop at breakeven? **87.5%, 1.75R, 5 ÷ 35 ≈ 0.14R → bank it.** (M12, M13)
4. Weekly long, first push up, Daily FTA #1 not yet broken. Move to breakeven? **No: Graveyard; the normal retest of entry stops you before the real move; wait for FTA #1 to break.** (M14)
5. Price stalls at FTA #1. What does it signal and what are the two planned responses? **Weakness; aggressive: close early in profit; conservative: be ready to stomach a retest of entry.** (M15)

## Final mastery exam (25)
1. (core; source Q5) What does "managing both sides" mean, and how do the historical $6,150 and $6,700 walkthroughs show it? **Active discretion on losers too, cutting a broken thesis before −1R; at $6,150 consecutive 1H closes used the level as support → misaligned, exit early; at $6,700 the one-candle poke closed back below and every 1H retest closed below → aligned, hold without tampering.**
2. (core; source Q6) Time-based management for (a) trapped-trader setups, (b) momentum breakouts, (c) S/R fades? **(a) need fast rejection; lingering lets trapped traders escape → breakout odds rise; (b) need immediate expansion; stalling on the line = absorption; (c) need a timely bounce; hugging/consolidating against the level (the $7,070 scratch) = supply exhausting.**
3. Define trade management and why it is "where good trade ideas go to die". **Every decision between open and full close; good chartists sabotage live positions there.**
4. What must you do before managing actively, and why? **Audit set-and-forget vs managed net R; so you manage from evidence, not feelings.**
5. What is the Dead Zone, and what are the course's management triggers? **No-trigger middle space after entry; triggers: contrary evidence, an expired window, structure to trail/range boundary, a thrust collapsing evolved R, an FTA.**
6. 4H trade: monitoring timeframes? **1H plus 30m/15m.**
7. Why do closes count more than wicks in alignment checks? **A wick can poke through and close back (as at $6,700); consecutive closes show acceptance (as at $6,150).**
8. Name the three cut-before-stop scenarios. **Resistance flipped to support; faded impulse with no counter-party; weak bounce then bodies closing below support.**
9. You cut a trade because you felt nervous though price behaved as planned. Course view? **Meddling: cuts are for evidence, not feelings.**
10. Shorted resistance; hourly closes now hold it as a floor. Course action and re-entry condition? **Cut before the stop; re-enter only if it drops back below.**
11. Why is asymmetric intervention so damaging to the equity curve? **Chopped winners paired with full −1R losers; managing the losing side transforms the curve.**
12. Breakout stalls on the line. What does it mean? **Aggressive buyers absorbed; momentum premise invalidated.**
13. Why write a time window down before entry? **So time becomes evidence like price, not a feeling afterwards.**
14. Trending vs ranging: which exit tool for each? **Trail under confirmed HLs; fixed TP at the opposing boundary.**
15. Trailing stop in a range instead of taking profit at resistance: risk? **Price mean-reverts back to entry.**
16. What is the Swing Trade Graveyard fix? **Don't move to breakeven before FTA #1 breaks.**
17. What does a clean break and flip of FTA #1 allow? **Trail behind it, add on the flip, or do nothing when little is at stake.**
18. Why does a thrust with no new structure call for a manual close rather than breakeven? **No swing to trail behind; breakeven risks the whole open profit to make the small remainder.**
19. EXAMPLE: long 100, stop 90, target 130; price 125. Planned R, open R, % of target? **3R, +2.5R, 83.3%.** (calc-R, calc-pct)
20. EXAMPLE: 3R trade, stop 10, target 30; one candle runs +27 with no structure. Open R, % of target, evolved R with stop at BE? **2.7R, 90%, 3 ÷ 27 ≈ 0.11R → bank it.**
21. EXAMPLE: same as Q20 but stop still at the original level. Evolved R? **3 ÷ 37 ≈ 0.08R.**
22. The source's 0.14R in the 35/40 rule: numerator and denominator? **5 remaining points ÷ 35 points of open profit at risk with the stop at breakeven.**
23. EXAMPLE: of your last 10 −1R losers, 7 showed clear early evidence; cut at −0.4R. R saved? **7 × 0.6 = 4.2R.**
24. EXAMPLE: winners +0.5, +0.8, +0.6; three −1R losers. Totals as taken and with losers cut at −0.3R? **−1.1R; +1.0R.**
25. EXAMPLE ([Tutor] window): a trap setup with a 3-candle window has spent 8 candles near the level, moving 0.1R. Classification and response? **Window expired, red flag: consider a scratch (as at $7,070).**
Fresh-numbers versions for retakes: Q19 gen 1; Q20–Q22 gen 2; Q23 gen 3; Q24 and Q4 gen 4; Q25 gen 5; concept Qs reworded with gen 6 scenarios.

## Exercise marking
- **Journal audit (10 losers; source Practical Exercise 2):** count of trades with early contrary evidence or expired time windows, each with the evidence named (hourly closes flipping the level, lingering at a trap level, bodies accepting below support); R saved computed in Python at −0.3R and −0.5R (e.g. 6 trades → 4.2R and 3.0R). In R only, no money amounts. No journal → mark the 10 tutor-described cases or set it as long homework. Pass = 10 reviewed, evidence named, R saved correct. Log `hw=Ex:n/10`.
Marking is educational: comment on method against course rules, never on whether to trade or how to manage a live position.
