# Breakouts vs Retests quizzes
Ask one question at a time; don't reveal the answer until they reply; recompute any numbers in Python if the learner's inputs differ; explain misses with the tutor-playbook.md misconception scripts (M-numbers). Save after every answer (tutor-playbook.md Progress tracking) so any quiz or exam resumes at the next unanswered question. Mini quizzes are **[Tutor]** material; final exam Q1–Q6 are the course's own exam (answers kept faithful), Q7–Q25 are [Tutor]. All prices are EXAMPLE or historical case studies, never current levels. Every number was computed in Python (rtt_check) and matches course.md.

## Marking rules
- Numbers: accept equivalent forms and sensible rounding (0.22R ≈ "about 0.2R"; 6.67R ≈ "about 6.7R" or "two-thirds short of 7R").
- Ambiguous answers ("the second one"): ask one clarifying question before marking.
- Multi-part questions: 1 mark only if every part is right; 0.5 if at least half are right. Concept answers: mark on the bolded key idea, not exact wording.
- A wrong answer: show the reasoning and the misconception script, log the weak spot (M# or calc-tag), go on; retries happen in the Retake rule. Score first attempts only.
- **Mini quiz pass: 4/5.** **Retake rule:** below 4/5, reteach the missed concepts (one turn each, new picture/example), then retest only the missed questions with fresh numbers (playbook generators) or reworded for concept questions. Pass = all retest questions right; if one is missed again, reteach once more with a different example and retest once more, then move on keeping it as a weak spot. Record e.g. `L2:3/5>2/2`; the first-attempt score stays on record.
- **Final exam pass: 20/25 (80%), and must-pass Q2 (fill guarantee vs R:R) must be right.** Failed exam: targeted review of every missed question's lesson (one concept + check question each, fresh generator problems for missed calc items), then retest only the missed questions on another day or session, reworded, with fresh numbers for any calc items among Q8, Q12, Q13, Q14, Q15; pass when the first-attempt score plus the corrected answers reaches 20/25 and the must-pass question is right; record `FE:17/25,FE2:22/25`. Each retake follows the same pass rule. After a second fail, keep reviewing weak spots in short sessions before FE3; never cap attempts.
- Half-finished exam: the progress file records answered questions and score so far (`FE:9/12@Q13`); resume at the next unanswered question, without re-asking answered ones and without the opening revisit (do it after).

## Mini quiz: Lesson 1
1. Which trading systems do the break/retest principles apply to? **Any system that identifies structural turning points or breaks (horizontal S/R, market structure, moving averages, trendlines, Ichimoku…).**
2. What does "confirmation quickly becomes cope-formation" mean? **Demanding confirmation can't remove uncertainty; even strict confirmation triggers only shift where you accept risk.**
3. True or false: a broken level must be retested before the breakout counts. **False: the break of structure is the significant event; markets owe no retest.**
4. In the historical BTC $20,000 example, what mistake did some traders make? **They shorted the breakout because price hadn't retested $20k, believing it "unconfirmed"; BTC ran toward $60,000.**
5. Resistance breaks upward. Name the two buying opportunities. **The breakout itself, or the topside retest of the broken resistance.** (both)

## Mini quiz: Lesson 2
1. What two things are traded off when choosing breakout vs retest? **Certainty / trade guarantee vs reward-to-risk.**
2. Breakout close entry: fill, certainty, R:R? **Guaranteed fill, higher certainty, inferior R:R.** (all three)
3. Retest limit entry: what's the risk you accept? **No fill guarantee: if price runs without pulling back you miss the trade (and lower certainty).**
4. EXAMPLE: resistance 50 breaks, candle closes 52, stop 48, target 58. R:R for a breakout entry and for a retest at 50? **52: 6/4 = 1.5R; 50: 8/2 = 4.0R.** (both)
5. Why does entering at the level improve R:R when stop and target are the same? **You're closer to the stop (smaller risk) and further from the target (bigger reward).**

## Mini quiz: Lesson 3
1. If no genuine breakout happened, what does buying the "breakout" mean? **Buying at resistance: a bull trap.**
2. When is a 4-Hour level broken? **When a 4-Hour candle closes beyond it.**
3. A 1H "breakdown" below Daily support is often…? **Just the Daily lower wick.**
4. In the historical BTC $52,000 example, what did the Daily close show and what did 1H buyers buy? **The Daily closed back below resistance (it held); 1H breakout buyers bought the Daily upper wick.** (both)
5. In the historical BTC $44,850 example, why did shorting the 1H breakdown fail? **Daily support held on every Daily close; the 1H closes below were inside the Daily lower wick → bear trap before a rally.**

## Mini quiz: Lesson 4
1. Define an immediate retest. **Trading at or near the level at the time it breaks (breakout close or the next candle's touch), with almost no time or space since the break.**
2. Define a rounded retest. **Trading the level after price has expanded far away and come back over significant time and space.**
3. Which has higher trap risk, and why? **Immediate: you may misjudge the break and buy the top of a deviation wick.**
4. Which is likelier to give no fill, and in what market? **Rounded, in parabolic trends (e.g. historical BTC through $20,000).**
5. In the historical ETH $1,420 example, describe both trades. **Immediate: on/just after the Daily close through $1,420. Rounded: weeks later after the rally toward $2,000, the pullback to $1,420 as support.** (both)

## Mini quiz: Lesson 5a
1. Why does Cred reject the 50/50 split? **Something is sub-optimal in every outcome: retest → worse average than waiting; no retest → only half size.**
2. What does Cred do instead? **Decide by context: 100% on the break if it's monumentally significant, or 100% on the retest if the close is too extended, accepting a miss.**
3. Price just left a multi-month accumulation range in its first parabolic leg. What should you expect about retests, per the UNI/AAVE examples? **Few or none: they broke 4–5 levels with zero Daily retests; pay up on the break or miss it.**
4. EXAMPLE: support 50 breaks, target 40, the breakdown candle closes at 42, stop 51. How much of the move is done, R if you short the close, R at a retest of 50? **80% (8 of 10 points); chase at 42: reward 2, risk 9 → 0.22R; retest at 50: reward 10, risk 1 → 10.0R.** (all three)
5. State both parts of the Inverse Precision Law. **Required entry precision is inversely related to (a) the size of the move you're after and (b) the significance of the level/idea.** (both)

## Mini quiz: Lesson 5b
1. What is a hidden retest? **An HTF breakout that looks like it never pulled back but retested one timeframe lower (seen only as a small HTF wick).**
2. Why is a fast, short-lived retest a good sign? **It shows real order-flow imbalance (trapped shorts covering/liquidated, breakout buyers piling in); lingering at the level suggests failure.**
3. Two ways to catch a hidden retest? **A resting limit at the broken level right after the breakout close, or watching one timeframe lower for the wick forming.** (both)
4. Strong HTF bear trend; a Daily resistance breaks up. Cred's golden rule? **No need to buy it; skip the long; short the failed breakout back below the level or the next HTF resistance higher.**
5. 1H resistance breaks up; price runs into Daily resistance, drops, and comes back to the 1H level from above. Buy the rounded retest? **No: contaminated; in the interim price hit an HTF target, so you'd be buying in front of a Daily move down using a weak Hourly level.**

## Final mastery exam (25; pass 20/25 with Q2 right)
**Course exam (Q1–Q6):**
1. Why is "Bitcoin broke $20,000, so it MUST come back to retest $20,000 to confirm it as support" a dangerous fallacy, and during which market phase are retests least likely? **The break of structure is the significant event; markets are under no obligation to retest. Least likely in the first trend-forming parabolic expansion leg out of a long sideways range (UNI and AAVE Daily: 4–5 levels broken with zero retests).** (both)
2. Compare trading the breakout close vs waiting for the retest on (a) fill guarantee, (b) certainty/momentum, (c) R:R. **Breakout close: (a) guaranteed fill, (b) higher momentum certainty, (c) inferior R:R (further from stop, closer to target). Retest: (c) superior R:R (at structure, close to invalidation), but (a) no fill guarantee and (b) lower certainty.** (must-pass; 0.5 if one side is fully right)
3. Why does Cred reject the 50/50 split entry? **It guarantees sub-optimal execution in 100% of outcomes: retest → much worse average than waiting (harder to manage while underwater on the first half); no retest → only half size on a winner.**
4. State the Inverse Precision Law for (a) move size and (b) structure significance. **Required precision is inversely correlated with both. Tight 3% range: a 1% entry difference hurts R:R a lot → demand precision/retest. Generational macro breakout (BTC $20,000 targeting $40,000+): 1–2% doesn't matter; penny-pinching for a perfect retest wick risks huge opportunity cost.**
5. What is a hidden retest, how does it look on the Weekly vs the Daily, and why is a fast retest bullish on a breakout? **The Weekly shows a straight-up move with only a small lower wick to the broken level; the Daily shows a clean, orderly pullback retest (BNB, BTC). A fast retest signals genuine imbalance (trapped sellers forced to cover); a breakout that stalls and lingers at the level is more likely to fail.**
6. Hourly support at $1,420 breaks; price drops to $1,400 (major Weekly/Daily support), bounces, returns to $1,420 hours later. Why is shorting that rounded retest a major mistake? **Always ask what happened between the break and the retest: price hit and bounced off Weekly/Daily support, so the short fades an HTF bounce with a weak Hourly level, standing in the path of a macro A-to-B move.**
**[Tutor] Q7–Q25:**
7. Name the two basic sell opportunities when support breaks. **The breakdown itself, or the underside retest.**
8. EXAMPLE: resistance 200 breaks, candle closes 210, stop 190, target 260. R for a breakout entry and for a retest at 200? **210: 50/20 = 2.5R; 200: 60/10 = 6.0R.**
9. Which timeframe's close decides whether a Weekly level broke? **A Weekly close (Time Frames Tutor: native or adjacent timeframe).**
10. A trader sees a 15m close above Daily resistance and buys. Name the trap and what they likely bought. **Timeframe trap; the Daily upper wick (bull trap).**
11. Give the internal monologue for an immediate and for a rounded retest. **Immediate: "Level X just broke: how do I get on board now?" Rounded: "This level broke and expanded away days/weeks ago; what do I do now price has returned?"** (both)
12. EXAMPLE: support 1,000 breaks, target 900, the candle closes at 930, stop 1,010. Fraction of the move done; R chasing the close; R at a 1,000 retest? **70%; 30/80 = 0.375R (≈0.38R); 100/10 = 10.0R.** (all three)
13. EXAMPLE 50/50: breakout close 12, level 10, stop 9, target 20. Average entry, blended R, pure-retest R? **11; 9/2 = 4.5R; 10/1 = 10.0R.** (all three)
14. EXAMPLE tight range: support 1.00, resistance 1.30, stop 0.95; chasing at 1.20 vs a retest at 1.00. R for each? **1.20: 0.10/0.25 = 0.4R; 1.00: 0.30/0.05 = 6.0R.** (both)
15. EXAMPLE macro: stop 17,000, target 40,000. R at 20,000 vs 20,800, and what share of the move is the 800 gap? **6.67R vs 5.05R; 4% of the 20,000-point move → precision barely matters.** (0.5 for two of three)
16. Quote or paraphrase Cred's summary maxim on precision. **"Don't be complacent where a good entry matters, and don't be greedy where a pristine entry isn't required."**
17. The last four breakouts on a coin all retested before continuing; it's a slow, mature trend. Chase the next breakout candle or wait? **Wait for the retest (precedent: the market has been offering retests).**
18. What forces price away fast after a major resistance breaks? **Trapped shorts covering (market buys) or getting liquidated, plus breakout traders piling in.**
19. In a sideways range, what are support and resistance for, and why not chase their breaks? **Support for buying, resistance for selling; range edges often deviate without acceptance and mean-revert, trapping chasers.**
20. In the historical AAVE/BTC example, what happened after the Daily close below the range low, and what is that pattern called? **Price reclaimed the level the next day and rallied to new highs: a bullish CDC / bear trap.** (both)
21. In the historical LTC/BTC example, what does the failed breakout teach? **In a strong HTF downtrend, resistance breakouts are likely bull traps; skip them.**
22. HTF bullish, a Daily support breaks and follows through. Where does Cred look to buy? **The next HTF support lower (or the reclaim if it's a bear trap).**
23. What single question protects you from the contaminated rounded retest? **"What happened between the initial break and the return to the level?" (Did price hit an HTF level in between?)**
24. Name the five tactical considerations. **50/50 false dilemma; market precedent & trend velocity; R:R viability & Inverse Precision; hidden retests; macro context.** (0.5 for 3–4)
25. Scenario: strong Weekly downtrend; a 1H resistance breaks up, price spikes into Daily resistance, falls back to the 1H level, and a learner wants to buy that retest with 50% now and 50% lower. Apply the course. **Contaminated rounded retest (hit Daily resistance in between → don't buy); counter-trend break in a bear HTF → skip; 50/50 split rejected.** (0.5 for two of three)

## Practical exercises: marking guidance
**Exercise 1, Hidden Retest Hunt.** For each of three Weekly breakouts (BTC, ETH, BNB or SOL): date, Weekly level price, breakout candle close, the next Weekly candle's low, and the Daily date and low of the hidden retest; then one Daily breakout with its 4H retest. Check (✓/✗ each): (1) a *major* horizontal resistance with a clean Weekly close above it; (2) the next Weekly candle expanded with no red-body pullback and a lower wick toward the line; (3) the Daily retest happened inside that Weekly candle and its low is the Weekly wick low; (4) where possible, recompute in Python from fetched klines (playbook Live data; Binance Weekly candles open Monday 00:00 UTC; prices from the feed, never invented); (5) the learner explains it in their own words ("the Weekly 'no pullback' was a Daily retest"). Pass: 3 valid Weekly cases + 1 Daily→4H case, prices within normal feed differences, and a correct conclusion. Common fails: minor level (M10 framing), Weekly candle that actually had a red pullback, Daily retest outside the candle's dates, confusing a deviation with a retest (M4).
**Exercise 2, Contaminated Rounded Retest Audit.** Three 1H examples on ETH/USD or BTC/USD, each with: the Hourly level and break time, the Daily/Weekly level it travelled into, the return time to the Hourly level, and what price did next. Check: (1) Daily/Weekly levels drawn first and distinct (bold colour); (2) the Hourly level genuinely broke (1H close), then price reached the HTF level, then returned for a rounded retest; (3) the outcome is described honestly (if price respected the 1H level that time, say so: it's a probability lesson, not a law); (4) times in UTC, recomputed from fetched 1H klines where possible; (5) the learner states the rule ("never fade an HTF bounce with an LTF rounded retest"). Pass: 3 valid examples and a correct rule. Debrief: link to M14 and Time Frames Tutor's Fading Freddy. Feedback is educational; never say whether to trade any level.
