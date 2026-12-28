# Market structure quizzes
Ask one question at a time; don't reveal the answer until they reply. Save progress after every answer (tutor-playbook.md, Progress tracking; file progress.md) so a quiz or exam can resume at the next unanswered question. Explain misses with the misconception scripts in tutor-playbook.md (log M#). All numeric answers were computed in Python when written; recompute in Python if you change numbers. Final exam Q1–Q6 are the course's own mastery questions; everything else is tutor-added. Hypothetical numbers only; never real live prices.

## Marking rules
- Numbers: accept sensible rounding (138.2 or 138; 2R or 2.0R). Fib answers must have the right direction (pocket between origin and extreme, nearer the origin at 0.786).
- Concept answers: mark on the bolded key idea, not wording. Multi-part: 1 if all parts right, 0.5 if partly right. Ambiguous: ask one clarifying question before marking.
- Wrong answer: show the working; in mini quizzes give one retry with new numbers from the tutor-playbook.md practice generators (marks on the first attempt).
- **Mini quiz pass: 4/5.** Below that: reteach each missed concept (one chunk + check question), then retest only the missed questions with fresh numbers or rewording; record "3/5 → retake 2/2"; move on once every missed concept is answered right. A retake miss → reteach again with a different picture, then one more fresh question; log the M# as a weak spot.
- **Final exam pass: 16/20 and both must-pass questions right: Q1 (swing and MSB definitions) and Q7 (applied swing identification).** The exam deliberately stays at 20 questions with 16/20 (80%, the same rate as the 25-question exams), so no unverified questions are added. Below that, or a must-pass miss: name the weakest lessons (from missed questions), run a targeted review of those sections plus their generator drills, then retest only the missed questions with fresh numbers and reworded concept questions (in a later session if possible); pass when the first-attempt score plus the corrected answers reaches 16/20 and both must-pass questions are right; record retakes (paste-back: `exam:15/20>18/20`). A missed question answered right at the retake counts as one of the two sessions needed to clear that weak spot. On a pass: the wrap-up and Ongoing stage in tutor-playbook.md.
- The exam can span sessions: keep earlier marks; continue at the next unanswered question. Offer it after Lesson 5; earlier only if asked, warning that later lessons are tested.

## Mini quiz: Lesson 1
1. Highs 100, 106, 103 and lows 50, 47, 49 on the same three candles. Swing high? Swing low? **106 is a swing high (lower highs both sides); 47 is a swing low (higher lows both sides).**
2. You plan to market-buy every bullish MSB you see. What does the course warn you'll become? **A glorified breakout chaser (golden warning, M1).**
3. Name the five swing filters. **Recency, magnitude of the subsequent move, visual smell test, confluence ("if in doubt, S/R it out"), bodies vs wicks with consistency.** (1 for 5; 0.5 for 3–4.)
4. True or false: market structure and trend are the same thing. **False**; an MA gives a binary read, structure is fractal and depends on filtering (M12).
5. An LTF bearish MSB inside an HTF bull trend usually means? **Not the end of the bull market; it's the mechanism pulling price into a macro HL (M3).**

## Mini quiz: Lesson 2
1. Define a bearish MSB. **A sequence of Higher Lows violated by a Lower Low.**
2. Sequence H200, L170, H190, L160, H180, L150, H185. Where's the bullish MSB? **185 breaking the 180 Lower High.**
3. Which variant is CryptoCred's preference? **C: body anchors and body close.**
4. Daily SH at 50; a 4H candle closes at 51, the Daily closes at 49.8. Daily MSB? **No; same-timeframe close rule (M6).**
5. Why does the course reject "you need a HL before the HH"? **Overly conservative and late (the historical ETH/BTC weekly example).**

## Mini quiz: Lesson 3
1. After a bullish MSB, what's the default bias, and what should a short holder consider? **Long setups; flatten, hedge or trail stops.**
2. Name the five counter-trend rules. **Shorter holds, conservative FTA targets, higher min R via tighter stop, aggressive evolving-R management, smaller size.** (0.5 for 3–4.)
3. Counter-trend long, entry 140, FTA 150, stop 130. R? How do you reach 2R correctly? **1R; move to an entry/stop with closer invalidation, e.g. stop 135 → 2R; never stretch the target (M8).**
4. Two lows: A bounced to a LH, B launched a HH. Which has the elite CV? **B.**
   (If they say A because it's lower or more recent: reteach 3.2.)
5. Name the four dangers of LTF confirmation. **Paralysis/over-trading, entry vs confirmation trade-off, missing V-reversals, habit of chasing candles.** (0.5 for 2–3.)

## Mini quiz: Lesson 4
1. Price breaks a SH, retests it and holds, then continues. Which setup? **Setup 1.**
2. Limit at the wick or the body: which gives a better entry, which fills more often? **Body = better entry, tighter risk; wick = more likely filled.**
3. Origin SL 100, new HH 200. Fib pocket? **121.4 (0.786) to 138.2 (0.618).**
4. HH, then closes below the breakout high, above the prior SL. Structure? **Still bullish: Setup 2 territory (M2).**
5. After a bullish MSB, price breaks and closes below the origin SL. What is it and why violent? **Setup 3 reversal; breakout, flip and dip buyers are all trapped and their exits are market sells.**

## Mini quiz: Lesson 5
1. A 15-minute LL during a Weekly uptrend: what's the right expectation? **Proportional: an LTF break doesn't cancel the HTF trend; it may time the HTF dip (M3).**
2. What must LTF charts do for a Daily chart to print a HL? **Break structure bearishly first.**
3. An MSB forms mid-range. Act? **No; only at range extremities (M5).**
4. Which MSB at a range high is worth acting on? **A bearish MSB.**
5. Uptrend HH, HL, then an equal high, HL intact. Name and meaning? **Bullish slowdown / failure to continue: less bullish, tighten stops or reduce size; not bearish yet.**

## Final mastery exam (20; pass 16)
Course questions (key ideas required for full marks):
1. **Must-pass.** Define a Swing High, Swing Low, Bullish MSB and Bearish MSB. **SH: high flanked by lower highs; SL: low flanked by higher lows; bullish MSB: LH sequence violated by a HH; bearish MSB: HL sequence violated by a LL; confirmed by a close on the same timeframe as the anchor.** (0.5 if one part missing.)
2. How do you "audit a level's CV" to separate elite from mediocre S/R? **Work back from a confirmed MSB to its origin; a SL whose bounce forced a HH (or SH whose drop forced a LL) is strong; one whose bounce only made a LH (or drop only a HL) is weak.**
3. The five counter-trend adjustments, and how to get the higher R? **Shorter holds, FTA targets, higher min R (e.g. 2R vs 1.5R), active evolving-R management, smaller size; higher R via closer invalidation, never a stretched target.**
4. Daily HH, then a close back below the broken SH. Why not bearish, and which setup? **Bullish structure is HHs and HLs; the HL needn't form at the breakout level; above the prior SL it's still bullish, moving from Setup 1 to Setup 2 (HL in the 0.618–0.786 pocket).**
5. Why is buying right next to the final SL invalidation in Setup 2 often a mistake despite the best R:R? **If the best bounce candidate (pocket + demand) has been closed below, the probability the SL holds has deteriorated badly; chasing R:R leads to low-probability stop-outs (M4).**
6. Explain Setup 3 and why it's more violent than a Setup 1 flip. **MSB one way, Setup 1 and Setup 2 both fail, close beyond the origin swing (e.g. LL below the SL that launched the HH); the MSB was an inducement trap: breakout, flip and Fib dip buyers all trapped and forced to exit with market orders.**
Tutor questions:
7. **Must-pass.** Highs 105,110,108,104,107,115,112,109,118; lows 100,104,101,98,102,108,105,103,110. List swing highs/lows and the structure. **SH 110, 115 (HH); SL 98, 103 (HL); bullish.**
8. Swing highs 126 then 121; a candle wicks to 123 and closes 120; the next closes 126. Under Variant B, which candle confirms the MSB? **The one closing at 126; the 123 wick only counts under Variant A (M9).**
9. Origin SL 20,000 → HH 30,000. Fib pocket? **22,140 (0.786) to 23,820 (0.618).**
10. Bearish: origin SH 3,000 → LL 2,400. Where do you look for the LH? **Pocket 2,770.8 (0.618) to 2,871.6 (0.786), ideally with S/R/supply confluence.**
11. Counter-trend short, entry 2,000, FTA 1,900. Which stop gives 2R? **2,050 (risk 50, reward 100).**
12. Name the four tiers of post-MSB behaviour. **Ultra-bullish no pullback; Setup 1 shallow retest; Setup 2 deeper HL; Setup 3 LL invalidation.**
13. Which two orthodox MSB rules does the course reject? **"HL before the HH" and "the broken LH must have preceded the absolute LL".**
14. Name the three confirmation variants. **A wick-to-wick; B wick anchor + close; C body anchor + body close.**
15. What's CryptoCred's middle ground to LTF confirmation? **Daily structure at Weekly levels; Daily structure in price discovery with no overhead levels (M7).**
16. In a Setup 1, what invalidates the trade? **A decisive close back through the broken MSB level.**
17. Bearish reversal Setup 3: which three groups are trapped? **Breakout buyers, S/R flip buyers, Fib dip (HL) buyers.**
18. Mid-range MSBs vs extremity MSBs. **Ignore mid-range (chop is chop); act on bearish MSB at range high, bullish at range low.**
19. Downtrend LH, LL, LH then an equal low. Meaning? **Bearish slowdown: sellers can't press new lows; reversal on the radar, not bullish yet.**
20. Why mark only 4–6 swings in Exercise 1 instead of every fractal? **Raw fractals are noise; obvious filtered swings are what most participants see, which makes structure reliable (M10).**

## Practical exercises: marking guidance
Exercise 1 (filtered vs unfiltered): pass if (a) the raw pass shows many swings (they can describe the noise), (b) the filtered pass has 4–6 swings that are obvious, recent and followed by large moves or sit at S/R, (c) they used one consistent wick or body method, (d) done quickly. Feedback: name any filtered swing that fails a filter. Asset choice: one they don't usually trade.
Exercise 2 (decision tree): per chart, pass if Setup 1 shows MSB level, breaking close (on the same timeframe) and shallow retest; Setup 2 shows price closing back through the breakout level, Fib drawn origin → new extreme, HL/LH inside 0.618–0.786 with S/R confluence (recompute their Fib levels in Python from their stated prices); Setup 3 shows the failed MSB, the close beyond the origin swing and the retest. Common fails: Fib drawn from the breakout level instead of the origin (calc:fib), Setup 3 marked when the origin swing never broke (M11), lower-timeframe close used (M6). Historical charts only for this exercise; a live chart the learner shares gets a chart review (tutor-playbook.md Boundaries), never a buy/sell call.
