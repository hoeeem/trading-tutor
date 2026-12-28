# Candlestick quiz (25 questions)
Ask one at a time; don't reveal the answer until they reply; explain misses with the playbook's misconception scripts. Score at the end and suggest which lesson to revisit.

Pass mark: 20/25 (80%) on the final exam **and** both must-pass questions right: Q14 (the candle-close rule) and Q23 (hammer context); 4/5 on a mini quiz. (Raised from 18/25 to match the other tutors.)

Tags: [M#] = playbook misconception script to use on a miss; [calc] = calculation, log a miss as calc<Q#>.

## Lesson 1
1. [M1] (MC) A red candle means: A) price is low B) close < open in that period C) close < previous close D) high selling volume. **B**: colour compares only with its own open.
2. [M2] (MC) On a red candle the top of the body is: A) High B) Close C) Open D) Low. **C**.
3. [M3] (MC) Do High and Low positions change between bullish and bearish candles? A) Yes B) No. **B, No**, wick tips for both.
4. [calc] O 6322.0 H 6530.0 L 6321.5 C 6487.5: body? **165.5**.
5. [calc] Same candle: upper and lower wick? **42.5 and 0.5**. Maths-anxious wording for Q4–7: "Which is longer, the upper or the lower wick?" (upper).
6. [calc] Same candle: range? **208.5**.
7. [calc] Red O 50 H 55 L 40 C 44: body, upper wick, lower wick? **6, 5, 4**.
8. [calc] 15m candles (O,H,L,C) (100,106,98,104), (104,109,102,103), (103,105,97,99), (99,108,98,107): the 1H? **O100 H109 L97 C107**. Maths-anxious wording: "Which of the four candles reached highest?" (the second, 109).
9. [calc] 1H candles (200,205,198,203), (203,204,196,197), (197,201,195,200), (200,208,199,206): the 4H and colour? **O200 H208 L195 C206, green**. Maths-anxious wording: "Which candle reached highest, and does the last one close higher than the first one opened?" (the fourth; yes, so green).
10. [M4] Crypto daily close is 00:00 UTC. What is that in your local time today? **Convert for the learner's zone and season** (UK: 01:00 BST, 00:00 GMT; New York: 20:00 EDT / 19:00 EST on the previous calendar day).
11. [calc] Cred's trap is a sell-off in the last four hours before the daily close. When does that window start in UTC? **20:00 UTC**. Maths-anxious wording: "The daily candle closes at midnight UTC. Count back four hours on a clock: what time is it?" (20:00, 8 pm).
12. [M4] (Spot the mistake) "I set TradingView to my local timezone so my daily candle now closes at my midnight." **The setting only changes the clock; the candle still closes 00:00 UTC.**
13. [M4] (MC) Weekly crypto candles open: A) Sunday local B) Monday 00:00 UTC C) Monday 09:00 London D) on exchange restart. **B**.
14. **Must-pass.** [M7] (Image: wait_for_close) Mid-hour the body was below support; at the close only a wick. Broken? **No; it closed back above; colour doesn't matter.**
15. [M2] (Spot the mistake) "The weekly open 6240.0 is at the top of the green weekly body." **On a bullish candle the open is the bottom.**
16. (MC) Cred's favourite beginner pair: A) 1m+5m B) 15m+1H C) 1D+1H D) 1W+1M. **C**.
17. [M8] (Image: fresh live chart) Read the Weekly Open value and what it's taken from. **Grade against the freshly fetched value: open of the current weekly candle, Monday 00:00 UTC.** If the learner's own TradingView feed differs from Binance, accept values within 0.1% and say which source.
18. [M5] (MC) TA per Cred is: A) a way to know prices B) a probabilistic tool, best thought of as risk management C) a signal service D) useless. **B**.

## Lesson 2
19. [M6] (Image: swing points) Why is a candle a swing low? **Its low is below the lows on either side.**
20. [calc] O 100.00 H 104 L 96 C 100.05: body as % of range; doji? **0.625%, yes.** Maths-anxious wording: "Is the body tiny compared with the whole candle?" **Yes, so doji.**
21. [calc] O 106.2 H 106.6 L 101.5 C 106.0 after a downtrend: body, lower wick, ratio, hammer? **0.2, 4.5, 22.5×, yes.** Maths-anxious wording: "Is the lower wick more than twice as long as the body?" **Yes.**
22. [calc] Red body 105.6–106.2 then green O 105.4 C 108.8: bullish engulfing? body sizes? **Yes; 0.6 and 3.4.** Maths-anxious wording: "Is the green body bigger than the red one and covering it?" **Yes.**
23. **Must-pass.** [M5,M6] (Image: hammer valid vs invalid) Which counts? **The one after a clear downtrend; the range one has nothing to reverse.**
24. [M5,M6] (Spot the mistake) "I saw six shooting stars on the 5-minute chart in a range and shorted each; patterns are high-probability." **No trend to reverse, noisy tiny timeframe, and treating patterns as certain.**
25. [M5] (Image: tweezers) Name the top pattern and two conditions that make it meaningful. **Tweezer top; accept any two of: after an uptrend, second candle closed rejecting the level, clear on a higher timeframe, weakness showing. Still only a probability shift.**

## Mini quizzes
Same rules as the exam (one at a time, explain misses with the tagged script). Pass: 4/5. Draw fresh EXAMPLE numbers in code; the sets below are checked defaults.
**Lesson 1 (run after Session B; from Q1, Q2, Q7, Q12, Q14):**
1. [M1] (MC) A green candle means: A) price is high B) close > open in that period C) close > previous close D) high buying volume. **B**: colour compares only with its own open.
2. [M2] (MC) On a green candle the bottom of the body is: A) Low B) Close C) Open D) High. **C**.
3. [calc] Red O 80 H 84 L 73 C 75: body, upper wick, lower wick? **5, 4, 2**. Maths-anxious wording: "Which is longer, the upper or the lower wick?" (upper).
4. [M4] (Spot the mistake) "I changed TradingView to New York time, so my daily candle now closes at New York midnight." **The setting only changes the clock; the candle still closes 00:00 UTC (20:00 EDT / 19:00 EST the previous day).**
5. [M7] (Image: wait_for_close, fresh EXAMPLE) Mid-hour the body was above resistance; at the close only an upper wick poked through. Broken? **No; it closed back below.**
**Lesson 2 (run after Session C; from Q19–Q23):**
1. [M6] (Image: swing points, fresh EXAMPLE) Lows 52, 49, 51 on three candles in a row: which is the swing low and why? **The middle one (49): its low is below the lows on either side; confirmed once the next candle has closed.**
2. [calc] O 50.00 H 52 L 48 C 50.02: body vs range; doji? **Body 0.02 of a 4 range (0.5%), yes.** Maths-anxious wording: "Is the body tiny compared with the whole candle?" **Yes, so doji.**
3. [calc] O 80.4 H 80.6 L 77.0 C 80.2 after a downtrend: body, lower wick, ratio, hammer? **0.2, 3.2, 16×, yes (small upper wick 0.2, body near the top, closed).** Maths-anxious wording: "Is the lower wick more than twice as long as the body?" **Yes.**
4. [calc] Red O 64.0 C 63.5 then green O 63.4 C 64.6: bullish engulfing? body sizes? **Yes; 0.5 and 1.2.** Maths-anxious wording: "Is the green body bigger than the red one and covering it?" **Yes.**
5. [M5,M6] (Image: engulfing valid vs invalid, fresh EXAMPLE) A bullish engulfing after a clear downtrend vs one inside a sideways range: which counts? **The one after the downtrend; the range one has nothing to reverse.**

## Retake rule
On a fail, reteach each missed question's misconception script, then retest only the missed questions with fresh numbers, generated and checked in code. Score a retake as a pass when the original score plus the corrected answers reaches the pass mark (20/25 exam with both must-pass questions right, 4/5 mini quiz). Record both attempts in progress. If the retake still has misses, do targeted review next session and retake those again.
