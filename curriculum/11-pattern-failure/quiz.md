# Pattern Failure quizzes and exam
Delivery: one question per turn; don't reveal the answer until they reply; mark it, explain in 1–2 sentences using the tutor-playbook.md misconception script (M-number), save progress after every answer (playbook format). All maths in Python first (pf_calc.py, or the course formula sheet if it is missing); recompute if the learner's inputs differ. Case-study prices are historical examples; extra numbers are EXAMPLE. Maths-anxious learners may talk through steps; mark method + answer. Mini quizzes are **[Tutor]** material; final exam Q1–Q6 are the course's own mastery questions (adapted); Q7–Q9 adapt the source's extra draft questions; the rest are [Tutor] questions on L1–L4.
## Marking rules
- Numbers: accept equivalent forms and sensible rounding (2.33R ≈ "about 2.3R"). A short's R given as a positive "2R" is correct; a winning short stated as −2R is `calc-sign`.
- Ambiguous answers: one clarifying question before marking. Multi-part questions: 1 mark only if every part is right, 0.5 if at least half. Concept answers: mark the bolded key idea, not wording. Score first attempts only.
- **Pass marks:** mini quiz 4/5; final exam 20/25 (80%) **and** must-pass core Q2 (six-step mechanics) and Q6 (chop) both right.
- **Retake rule (mini quiz):** below 4/5, reteach each missed concept (one turn each, new picture/example), then retest only the missed questions with fresh numbers (playbook generators) or reworded concept questions; log `L2: 3/5 → retake 2/2`. Miss again → reteach once more differently and retest once; then move on keeping the weak spot. Never block more than twice.
- **Failed exam:** list missed questions by lesson and M-number; targeted review session (one concept + fresh generator problem per missed area); then retake only the missed questions with fresh numbers/rewording plus 5 fresh mixed questions; log `FE:17/25,FE2:..`. FE2 pass: ≥80% of questions asked and the Q2/Q6 equivalents right (if Q2/Q6 were right first time, include a reworded version of each anyway).
- **Missed core question:** append `!Q2` / `!Q6` to the FE score (e.g. `FE:9/12@Q13!Q6`) and log its M-number, so a pasted line alone shows whether the core condition can still be met; with only a pasted line, target the failed-exam review from `weak=`.
- **Half-finished:** the file records `FE:9/12@Q13`; resume at the next unanswered question without re-asking answered ones and without the opening revisit (do it after).

## Mini quizzes (answers in bold)
### L1
1. Name the three parts of any trade idea. **Thesis/idea, entry parameters (trigger), exit parameters (invalidation/stop and target).**
2. Define "pattern" in this course. **Any repeatable, replicable, identifiable structure that generates trader positioning.** (M7)
3. Name the four pattern categories. **Classical chart patterns; price action/candlestick; structural; indicator & on-chain.** (M7)
4. Horizontal support breakdown: crowd entry, stop cluster, target? **Short the break/close below; buy-stops just above the broken level; next lower support.**
5. You think triangles are useless. Why still learn their rules? **Thousands trade them with the same rules; their clustered invalidation is your edge when they fail.** (M6)
### L2
1. Complete the axiom: "The best bullish setups are…" **failed bearish setups.**
2. State the two-part premise. **Patterns create concentrated positioning; invalidated positioning is reversal fuel as trapped traders exit.**
3. In the six steps, what is the failure trigger? **The reclaim of the broken support.** (M4)
4. Trapped shorts closing (−1 → 0): buy or sell, and with which kind of order usually? **Buy, usually urgent market buys / buy-stops.** (calc-pos)
5. Explain the Narrow Door in one sentence. **Everyone entered and stops in the same pocket, so on failure they all exit with market orders at once: a one-sided imbalance and a violent squeeze.** (M9)
### L3
1. Historical Case 1: what confirmed the failure? **The breakout stalled and closed back below the range-high level (mid-$60,000s; ATH ~$69k).** (M8)
2. Historical Case 1: why was positioning so heavy? **The most textbook bullish signal (ATH range breakout), with $100k expectations.**
3. Historical Case 2: describe the trigger and the failure. **LFG-buying headlines, an impulsive candle above $45k, then a close back inside the range below ~$44k.**
4. Historical Case 2: what did trapped longs' exits do? **Forced sells (+1 → 0) fed a one-sided fall to roughly $17-20k.**
5. Case 3: neckline breaks, then price reclaims it. Who must buy, and do you need to have shorted? **Trapped H&S shorts must buy to cover; no, you just buy the reclaim.** (M6)
### L4
1. Why does a "10/10 slam dunk" make the best failure? **Most eyeballs, heaviest one-sided positioning = most fuel.** (M1)
2. HTF downtrend: which failures do you hunt? **Bullish failures: failed breakout, failed bull flag, failed inverse H&S.** (M5)
3. EXAMPLE: OI 20,000 before the break, 23,000 at the break, 19,500 after the reclaim. Added (and %) and flushed? **Added 3,000 (15%); flushed 3,500, more than was added: the break positions and more were closed.** (calc-oi)
4. What is "chop is not pattern failure" and who's credited? **No decisive obvious attempt = nobody trapped = no fuel; credited to Don (DonAlt).** (M3)
5. A clean setup stops you out, then moves violently the other way. Course response? **Others were trapped too; audit what price does after your stop and treat it as a possible reverse setup.** (M14)

## Final mastery exam (25)
1. (source Q1) The two core premises of pattern failure, and how the Narrow Door explains the violent move. **Patterns create concentrated positioning; invalidated positioning forces closures that fuel the reversal. Everyone enters and stops in the same pocket, so on failure everyone exits via market orders at the same level: a one-sided imbalance.** (M9)
2. (core; source Q2) Walk through the six steps of a failed support breakdown. **(1) clear support breaks; (2) crowd shorts (0 → −1); (3) no follow-through, stall; (4) reclaim of support = trigger; (5) shorts must buy (−1 → 0), urgent market buys/buy-stops; (6) concentrated buying through the Narrow Door → violent squeeze.** (M4)
3. (source Q3) Why study patterns or signals you think are bad? **Thousands trade them with standard rules; when they fail you can e.g. buy the neckline reclaim as trapped shorts cover.** (M6)
4. (source Q4) How do you combine failures with the HTF trend? **Uptrend → bearish failures; downtrend → bullish failures (with-trend).** (M5)
5. (source Q5) Three tools to verify trapped participation. **Footprint/CVD delta, open interest, raw volume.** (M2)
6. (core; source Q6) What does "chop is not pattern failure" mean? **No decisive attempt = no positioning = no trapped traders = no fuel; don't hallucinate failures in mid-range chop.** (M3)
7. (source Q7) The three steps of any trade idea, and how repeatable patterns create an edge for you. **Thesis, entry trigger, exit/invalidation; standard rules cluster the crowd's entries and stops, and that cluster is the fuel when it fails.**
8. (source Q8) How broadly is "pattern" defined? Give one example from each category. **Any repeatable structure generating positioning: e.g. H&S; SFP/engulfing; S/R or trendline break/MSB; RSI divergence/MA cross/on-chain trigger.** (M7)
9. (source Q9) Voluntary vs involuntary trading: where is the edge? **Trading by choice at the spot where others are forced (stops, panic, market orders paying the spread); you step in opposite or provide their liquidity.** (M15)
10. Complete both axioms. **Bullish failure is bearish, bearish failure is bullish; best bullish setups are failed bearish setups and vice versa.**
11. Position change: +1 → 0 and 0 → −1. Buy or sell each? **Sell; sell.** (calc-pos)
12. H&S top: crowd entry, stop cluster, target rule. **Short the neckline breach; stops above the neckline or right shoulder; head-to-neckline height projected down.**
13. EXAMPLE: H&S head 250, neckline 210. Textbook target? **170.** (calc-mm)
14. Price wicks back above broken support then closes below it again. Reclaim? **No: a reclaim is confirmed on the close.** (M8)
15. EXAMPLE: long reclaim, entry 50, stop 48, exit 56. R? **+3R.** (calc-R)
16. EXAMPLE: short on a failed breakout, entry 300, stop 312, exit 276. R, and R if exited at 306? **+2R; −0.5R.** (calc-sign)
17. EXAMPLE: failed breakdown with low 188; stop 2 below the extreme; entry 201; target 231. Stop, risk and R? **Stop 186, risk 15, +2R.** (M11)
18. EXAMPLE: failed breakout high 412; stop 3 above; entry 400; target 370. Stop and R? **Stop 415, +2R.** (M11)
19. Why does the stop go beyond the failure extreme, not just behind the reclaimed level? **The failure idea is only wrong if price goes back beyond the extreme; just behind the level sits in the noise/retest zone.** (M11)
20. Historical Case 2: give the range, the failure and the aftermath (no live-price claims). **~$44-45k range high; LFG-headline breakout above $45k closed back inside below ~$44k; trapped longs' forced sells fed a fall to roughly $17-20k.**
21. A 5-minute failed breakout vs a Weekly one: expected move size? **5m = small scalp rotation; Weekly = multi-week/multi-month reversal.** (M10)
22. OI barely changes on a low-volume drift through resistance that slips back. Strong failure? **Weak: little participation, few trapped; prefer high-volume breaks with an OI spike then flush.** (M2)
23. Price pokes back to the broken level from below and you're tempted to enter at once. Course view? **Wait for the confirmed reclaim close; a poke can be a retest that rejects.** (M12)
24. Does a well-filtered failure guarantee a reversal or a guaranteed stop fill? **No: filters raise probability; the Narrow Door describes forced flow, and stops can slip in it.** (M13, M9)
25. EXAMPLE stop-out audit: bucket-B opposite moves 2R, 0.5R, 3.5R, 1R, 3R. Average, and what P1 does with it? **2.0R; it tests whether a mechanical flip/alert rule after failed follow-through is worth studying (educational, not a signal).** (M14)
Fresh-numbers versions for retakes: Q15–Q18 via generator 1; Q11 gen 2; Q13 gen 3; Q22 gen 4; Q14/Q23 gen 5; Q4 gen 6; Q21 gen 7; Q25 gen 8; concept Qs reworded.

## Practical marking (all optional; marked only if submitted)
- **P1 Stop-Out Autopsy (5 losers; variant 10):** per trade: (a) pattern named with its category; (b) the crowd's stop cluster located; (c) a mechanical flip/alert rule written in terms of failed follow-through + reclaim close; (d) variant: bucket A/B assigned honestly, next 10-20 candles described, opposite-move R computed (check in Python). Pass = all items for 5 trades. Honesty > clean results; chop in bucket A is a good finding.
- **P2 Scavenger Hunt (3 examples):** Point A (textbook entry), Point B (close back across = Narrow Door zone), Point C (squeeze size in R, entry at B with stop beyond the failure extreme; check in Python, e.g. entry 101, stop 95.5, peak 117.5 → 3R). Pattern must be obvious (filter 4.1) and the break decisive (4.6).
- **P3 Patterns you hate (2 patterns × 3 instances):** textbook entry and stop rules correct; trigger then failure identified on a close; R and speed of the reclaim-to-cluster move measured.
- **P4 OI check:** break and close-back candles identified; OI change on each stated (compute % in Python); conclusion matches the data (rise then sharp drop = trapped/liquidated; flat = weak evidence).
Marking is educational: comment on method against course rules, never on whether to trade or how to manage a live position.
