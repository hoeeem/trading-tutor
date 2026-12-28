# Multi-Timeframe Analysis quizzes
Ask one question at a time; don't reveal the answer until they reply; recompute any numbers in Python if the learner's inputs differ; explain misses with the tutor-playbook.md misconception scripts (M-numbers). Save after every answer (tutor-playbook.md Progress tracking) so any quiz or exam resumes at the next unanswered question. Mini quizzes are **[Tutor]** material; final exam Q1–Q6 are the course's own exam (answers kept faithful), Q7–Q25 are [Tutor]. All prices are EXAMPLE or historical case studies, never current levels. Numbers were computed in Python (168h per Weekly candle; 12h = 7.1%, 18h = 10.7% of one; 2–3 Weekly candles = 336–504h) and match course.md.

## Marking rules
- Numbers: accept equivalent forms and sensible rounding (10.7% ≈ "about 11%", "just over a tenth"; 0.18 candle ≈ "about a fifth").
- Ambiguous answers ("the higher one"): ask one clarifying question before marking.
- Multi-part questions: 1 mark only if every part is right; 0.5 if at least half are right. Concept answers: mark on the bolded key idea, not exact wording.
- A wrong answer: show the reasoning and the misconception script, log the weak spot (M# or calc-tag), go on; retries happen in the Retake rule. Score first attempts only.
- **Mini quiz pass: 4/5.** **Retake rule:** below 4/5, reteach the missed concepts (one turn each, new picture/example), then retest only the missed questions with fresh numbers (playbook generators) or reworded for concept questions. Pass = all retest questions right; if one is missed again, reteach once more with a different example and retest once more, then move on keeping it as a weak spot. Record e.g. `L3:3/5>2/2`; the first-attempt score stays on record.
- **Final exam pass: 20/25 (80%), and must-pass Q6 (native-timeframe invalidation) must be right.** Failed exam: targeted review of every missed question's lesson (one concept + check question each, fresh generator problems for missed calc items), then retest only the missed questions on another day or session, reworded, with fresh numbers for any calc items among Q7, Q8, Q14, Q15, Q19, Q20, Q21; pass when the first-attempt score plus the corrected answers reaches 20/25 and the must-pass question is right; record `FE:17/25,FE2:22/25`. Each retake follows the same pass rule. After a second fail, keep reviewing weak spots in short sessions before FE3; never cap attempts.
- Half-finished exam: the progress file records answered questions and score so far (`FE:9/12@Q13`); resume at the next unanswered question, without re-asking answered ones and without the opening revisit (do it after).

## Mini quiz: Lesson 1
1. Define MTFA in one sentence. **Synthesizing price action across more than one timeframe into one coherent, actionable view.**
2. Why is "trade with the trend" useless on its own? **One market has several, often conflicting, trends on different timeframes at once (e.g. Weekly down, Daily range, Hourly up).**
3. "1H Higher High" + "inside a Weekly downtrend" = ? **A minor corrective bounce (a Weekly Lower High forming), likely to roll over; not a bull breakout.**
4. (MC) Price hits an isolated 15m support with no HTF confluence. Is a 50–70 pip rally a reasonable expectation? A) yes B) no. **B**: bigger moves come from HTF levels (Principle 2).
5. EXAMPLE: price has consolidated at a Weekly resistance for 12 hours. How much of one Weekly candle is that, and what's the right way to judge it? **12/168 = 7.1% of one candle (under 10%); count Weekly candles, not hours: 2–3 Weekly candles (336–504h) is normal.** (both parts)

## Mini quiz: Lesson 2
1. What is "tank-visor" tunnel vision? **Looking only at your trading timeframe (e.g. 5m/15m) and missing HTF levels that decide the trade.**
2. In the scalper trap, what really stopped him out and how was it avoidable? **An unmapped Weekly resistance just above his 15m breakout entry; map Weekly levels first.**
3. Quote or paraphrase the Law of Object Permanence on charts. **An HTF level you haven't drawn still exists.**
4. Match each task to its timeframes: bias, levels, entry triggers. **Bias 1M/1W/1D; levels 1W/1D refined on 4H/1H; triggers 1D/4H/1H.** (0.5 for two of three)
5. State Cred's personal rule of engagement. **No Daily logic (Daily bias or a Daily level) in the setup → no trade.**

## Mini quiz: Lesson 3
1. A Weekly downtrend; a strong 1H bullish engulfing prints. Has the trend reversed? **No (Law 1): reversal evidence must form on the same HTF.**
2. After weeks of green Daily candles, one red Daily candle. Trend over? **No (Law 2): presume continuation until the HTF proves otherwise.**
3. HTF bearish, 1H prints Higher Highs in a sharp rally. Professional interpretation? **A counter-trend retracement to fade (short) for continuation until Weekly/Daily structure breaks (Law 3).**
4. EXAMPLE: a trend makes 4 corrective bounces then reverses on the 5th; each fade wins 1R, the final fade loses 1R. Fader's net? Bottom-picker who bought each of the 4 failed bounces and lost 1R each? **Fader +4 − 1 = +3R; bottom-picker −4R.** (both)
5. Price spikes below clean Equal Lows. What does it mean in a bearish HTF vs a bullish HTF? **Bearish: genuine breakdown/Lower Low, continuation down. Bullish: SFP/stop-run grab trapping bears, reversal up (Law 4).** (both)

## Mini quiz: Lesson 4
1. Step 1: which chart, which point, how drawn? **Weekly/Daily; standout inflection (highest/lowest Daily close before an impulsive move); thick line in a dedicated HTF colour, labelled.**
2. Why thick? **Reminds you it's a broad area of interest, not a tick-perfect line.**
3. Step 2: what do you look for on the 4H/1H? **In the same price neighbourhood, the highest (lowest) 1H close right before the impulsive move that broke structure; thin line, different colour.**
4. EXAMPLE: Daily closes 1,860 / 1,905 / 1,890, then an impulsive drop; 1H closes in that area 1,882 / 1,897 / 1,893, then the impulse. Give the box. **Highest Daily close 1,905; highest 1H close 1,897 → box 1,897–1,905 (labelled H1 + D1 Resistance).**
5. Why is the box better than 8 separate 1H lines? **The Daily filters out the one 1H level that matters: 1H precision plus Daily stopping power, clean chart.**

## Mini quiz: Lesson 5
1. Who is Fading Freddy? **A trader who draws all levels identically without timeframe labels and fades HTF moves using nearby LTF levels.**
2. Price bounces off Weekly + Daily support; a 15m resistance sits $20 above. Fade it? **No: the HTF bounce should produce a move visible on W/D and steamroll it; delete it or use it as an S/R flip to add once broken.**
3. 1H counter-trend bounce inside a bearish dominant trend runs into a Daily resistance. Fade it? **Yes: elite, trend-aligned, HTF level vs weak LTF move (high-EV short).**
4. Default FTA rule? **Same timeframe as the setup (1H setup → opposing 1H level).**
5. EXAMPLE: 1H long at 50.0, stop 49.0, 1H resistance 51.5, next Daily resistance 54.0, strong bullish Daily bias. Which FTA, and R:R? **Skip 1H; Daily 54.0 → 4.0/1.0 = 4.0R (vs 1.5R at 51.5).**

## Mini quiz: Lesson 6
1. A 1H closes below a Weekly support. Is the Weekly level broken? **No; LTF closes don't invalidate HTF levels; that's often the wick being built.**
2. In the historical $8,730 example, what did Crypto Twitter forget? **Two Weekly candles take two full weeks; days of Daily/4H consolidation is normal at a Weekly level.**
3. In the historical $9,500–$9,600 example, what happened after the 4H close above Weekly resistance? **Next 4H candles closed back below → Weekly rejection wick → dump; breakout buyers bought the top.**
4. Name the adjacent pairing for a 4H setup and for a Weekly setup. **4H → 4H/1H; Weekly → Weekly/Daily.** (both)
5. What is the 1-quarter prescription and who is it for? **About 90 days trading only off the Daily (observing LTFs) for traders who exit early / get shaken by LTF noise.**

## Mini quiz: Lesson 7
1. First checklist question? **What is the dominant trend (if any) on Monthly, Weekly, Daily?**
2. A 15m chartist: which levels are they most likely to miss? **Weekly and Daily.**
3. Price just got rejected by a Weekly ceiling $50 above; you want limit bids at a 15m support. Which checklist question flags this? **Q3: what structure is price coming FROM? (plus Q4's X-with-Y test).**
4. Name the three entry approaches the checklist lists. **Blind limit at a refined HTF+LTF box; native candle close; LTF MSB trigger.**
5. When must the management/invalidation timeframe be chosen? **Before entry, locked in advance (Q6).**

## Final mastery exam (25; pass 20/25 with Q6 right)
**Course exam (Q1–Q6):**
1. Why is "Price printed a 1H Higher High, which is bullish" incomplete, and how does a Weekly downtrend alter it? **Every single-timeframe signal must be qualified by dominant HTF context; inside a Weekly downtrend the 1H HH is a counter-trend corrective bounce (forming a Weekly Lower High) likely to fail and roll over.**
2. Why do retail traders panic at 18 hours of consolidation at Weekly resistance, and what's the correct measure? **They measure clock hours, not relative candles on the level's native timeframe; a Weekly level may take 2–3 Weekly candles (2–3 weeks); 18h is a tiny fraction of one Weekly candle.** [Tutor: 18/168 = 10.7%; don't mark down "about a tenth"; mark down "under 10%" only if used to argue the wrong conclusion.]
3. Who is Fading Freddy and why does he lose? **He draws all levels identically without timeframe labels and fades a move off major HTF structure using a nearby LTF level; a valid W/D bounce produces a move visible on W/D and steamrolls intraday resistance.**
4. How does bullish vs bearish HTF bias reverse the meaning of a spike below Equal Lows? **Bearish: genuine MSB/Lower Low, support failure, continuation down. Bullish: SFP/stop-run liquidity grab reversing up for continuation.**
5. How does HTF bias alter the FTA rule? **Normally FTA on the same timeframe as the setup; if an Hourly long aligns with a strong bullish Daily bias, skip the Hourly FTA and target the next Daily resistance.**
6. You're long at Daily support; 2 hours later a 1H candle closes below it. Close as invalidated? **No. Invalidation on the native (Daily) or adjacent (12H) timeframe; an LTF close below an HTF level is often the intraday construction of the HTF wick.**
**[Tutor] Q7–Q25:**
7. EXAMPLE: 30 hours at a Weekly level. Fraction of one Weekly candle? **30/168 ≈ 0.18 (17.9%).**
8. How many hours do 2–3 Weekly candles span? **336–504 hours.**
9. Name the three expectation principles. **HTF trends last longer/harder to reverse; bigger moves from HTF levels; proportionally more time to resolve at HTF levels.** (0.5 for two)
10. State the Relative Candle Rule. **Judge consolidation time by counting candles on the level's own timeframe, not by the clock.**
11. Name the four modular tasks. **Bias; levels; entry triggers; targets/management.** (0.5 for 2–3)
12. Your setup has only a 15m level and no Daily bias or Daily level. What would Cred do? **Not take it (no Daily logic).**
13. Which law says one red Daily candle after weeks of green doesn't end the trend, and what's the comparison? **Law 2, presume continuation; like RSI staying overbought/oversold for weeks.**
14. EXAMPLE: 3 bounces each faded for +2R, then the turn costs −1R. Net? **+6 − 1 = +5R.**
15. HTF bullish. Resistance breaks and price returns to it from above. What do you expect, and what's the action word? **Broken resistance flips to support; buy dips.**
16. HTF bearish: what do you expect from support, from resistance, and from broken support? **Support fails; resistance holds; broken support flips to resistance (sell rallies).** (all three)
17. Why does the source heading say four laws but list three, and what's the fourth here? **[Tutor] The heading lists three numbered laws; this course makes §3.2 (HTF bias flips identical price action) Law 4.**
18. In Step 3, what are Options A, B, C, and which is preferred? **A: only 1H level; B: only Daily level; C (preferred): box between Daily close and 1H close, labelled H1 + D1.**
19. EXAMPLE support version: Daily closes 41.8 / 40.9 / 41.3, then an impulsive rally; 1H closes 41.1 / 40.95 / 41.05 then the impulse. Box? **Lowest Daily close 40.9; lowest 1H close 40.95 → box 40.90–40.95, labelled H1 + D1 Support.**
20. EXAMPLE wick autopsy: Weekly support 50.0; 1H closes 50.2, 49.8, 49.6, 49.9, 49.4, 49.7, 50.1, 50.6. How many 1H closes below 50, and how many 4H closes below (4H close = every 4th 1H close)? **1H: 5 (49.8, 49.6, 49.9, 49.4, 49.7). 4H closes 49.9, 50.6 → 1 below.**
21. EXAMPLE FTA: 1H long at 200, stop 196, 1H resistance 206, Daily resistance 224, neutral range. FTA and R:R? **Neutral → same timeframe: 206 → 6/4 = 1.5R.**
22. A trader enters a Daily setup and starts managing it on the 5m 30 minutes later. What's wrong, and what timeframes should they use? **Mismanagement off the native timeframe; manage on Daily/12H.**
23. When is an Hourly close below a Daily level persuasive to someone, per the course, and why is that a warning? **Only if they're over-leveraged and watching a zoomed-in P&L; otherwise an Hourly close against a Daily level isn't persuasive invalidation. Wait for a close on the native timeframe (Daily) or the adjacent one (12H).** [Tutor] Feeling pushed out by an Hourly close usually points to position size; the Risk Management Tutor covers that.
24. Name all six checklist questions. **Dominant trend; HTF and LTF levels mapped; structure price is coming from; is fade/continuation reasonable (X-with-Y); entry parameters and timeframe of engagement; management/invalidation timeframe locked.** (0.5 for 4–5)
25. Scenario: Weekly uptrend; price drops into Weekly + Daily support and bounces; a 1H resistance sits just above; a learner wants to short it and manage on the 5m. Apply the course. **Fading Freddy (X = W/D bounce, Y = 1H → NO); HTF bullish → support holds, resistance breaks; manage on the native timeframe, not 5m.** (0.5 for two parts)

## Practical exercises: marking guidance
**Exercise 1, Level Refinement Lab.** Learner shares a screenshot or lists, per zone: pair, Daily close price and date, 1H close price and time, which impulse it launched. Check (✓/✗ each): (1) Daily chart used first; (2) one resistance peak and one support floor; (3) each D1 line = the highest Daily close before a down-impulse (resistance) or lowest Daily close before an up-impulse (support), not a wick, not a random candle; (4) thick blue lines labelled D1 Zone; (5) the H1 line sits inside/near the D1 neighbourhood and is the 1H close that launched the impulse; (6) thin red line; (7) box between them labelled D1 + H1; (8) surrounding minor 1H lines deleted (chart has two boxes, not clutter). If prices are given, verify with fetched klines (playbook Live data) when possible and recompute box width in Python. Pass: 2 correct boxes with all of 3, 5, 7, 8 ✓. Common fails: H1 line from a different area (M8), wick used instead of close (M8), lines unlabelled (M5), extra lines kept (M8). Feedback is educational; never say whether to trade the box.
**Exercise 2, Wick Autopsy.** For each of three Weekly candles: date, Weekly level price, candle type (hammer/pinbar or shooting star), counts of 1H and 4H closes beyond the level inside the wick, whether a Daily also closed beyond. Check: (1) three distinct Weekly candles that wicked through a *major* Weekly level and closed back inside (body on the original side); (2) the drill-down was the period when the wick tip formed; (3) counts are plausible and, where possible, recomputed in Python from fetched 1H/4H klines (Binance klines; count closes strictly beyond the level; times in UTC, Weekly candles open Monday 00:00 UTC); (4) the learner writes the lesson in their own words ("those LTF closes were the wick being built; a 1H-chart trader would have been stopped at the bottom"). Pass: 3 valid candles, counts within ±1 of the recomputed values (or explained differences from a different data feed), and a correct conclusion. Debrief: how many LTF closes beyond the level a native-timeframe trader ignored; link to M2. Feedback is educational; never say whether to trade it.
