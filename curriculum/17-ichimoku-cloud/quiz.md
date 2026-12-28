# Ichimoku quizzes and exam
Content is in course.md; the flow and saving rules are in tutor-playbook.md. Ask one question per turn. Save after every answer (score so far, `next: L<x> Q<n>`, `XC Q<n>` or `FE Q<n>`). All numbers are asserted in ich_check.py; they are labelled EXAMPLE.

## Marking
- Mini quiz: 5 questions, pass = 4/5. Exercise check (XC): 5 questions, pass = 4/5, doesn't gate the exam. Final exam: 25 questions, 1 mark each (half marks where shown), pass = 20/25 (80%) **and** all five core questions right: Q1–Q5, the source's own exam (midpoints vs averages; the five lines and the cloud's 26-period projection; TK grading; why ranges fail; the Chikou). They are must-pass because every reading in the course is built on them.
- Accept answers in the learner's own words if they contain the bold key idea. For number answers, accept rounding to 2 decimal places; a correct method with an arithmetic slip gets half a mark plus a calc-tag. For offsets accept 26 or TradingView's 25 (course.md F1).
- After every answer: right/wrong, a one-line why, and log an M# (or calc-tag) if wrong. **Missed core question:** append `!Qn` to the FE score (e.g. `FE:9/12@Q13!Q3`) and log its M-number, so a pasted line alone shows the core condition has failed.

## Retake rule (mini quizzes)
On a fail: reteach each missed concept (one turn each, using its M-script and a new example), then retest **only the missed questions with fresh numbers or a fresh scenario** (use the playbook generators). Pass = all retaken questions right. If it is still wrong, reteach once more with a diagram and retest again; then move on, leaving the M# logged as a weak spot. Record it as `L3:3/5>2/2`.

## Mini quizzes
**L1**
1. What does "Ichimoku Kinko Hyo" mean? **"One-Look Equilibrium Chart."**
2. How is its calculation different from a standard moving average? **It plots midpoints (highest high + lowest low) ÷ 2, not averages of closes.** (M4)
3. EXAMPLE: highest high 48, lowest low 40 over the period. Midpoint? **44.** (calc-mid)
4. What are the classic settings, and what week were they built around? **9/26/52; the 6-day trading week.**
5. Which crypto-adjusted settings does the source mention, and what does the author advise? **20/60/120; master the classic 9/26/52 first.** (M15)
**L2**
1. Name the five lines. **Tenkan-sen, Kijun-sen, Senkou Span A, Senkou Span B, Chikou Span.** (half for four)
2. EXAMPLE: 26-period highest high 1,240, lowest low 1,180. Which line, and its value? **Kijun-sen, 1,210.** (M5, calc-mid)
3. EXAMPLE: Tenkan 1,225, Kijun 1,210. Span A, and where is it drawn? **1,217.5, 26 periods ahead.** (M6, calc-span)
4. EXAMPLE: that Span A with Span B 1,230. Cloud colour and thickness? **Red; 12.5.** (M10, calc-span)
5. Thick vs thin cloud? **Thick = strong S/R that's hard to break; thin = weak S/R price can slice through.** (M13)
**L3**
1. Name the four reading checks in order. **Price vs cloud; cloud colour/twists; TK cross graded by location; Chikou.** (half for three)
2. Price inside the cloud: reading, and what the source suggests? **Consolidation/uncertainty; stand aside or trade the range with tight risk.** (M3)
3. EXAMPLE: bullish TK cross, close 64, cloud between 58 and 61. Grade? **Strong (above the cloud).** (M2)
4. EXAMPLE: close 41.2; the candle 26 periods back has high 39.8 and low 38.9. Chikou reading? **Bullish (above).** (M9)
5. What is a bullish Kumo twist, and what does it signal? **Span A crosses above Span B, the future cloud turns green: a potential future trend shift, not a reversal call.** (M11)
**L4**
1. Why is Ichimoku called lagging? **26- and 52-period lookbacks: it confirms trends, rarely picks tops or bottoms.** (M16)
2. What happens to the lines and cloud in a tight range? **Tenkan and Kijun intertwine, the cloud thins and flattens, TK crosses give false signals.** (M14)
3. Best practice, per the author? **Use it as a trend filter, not a range oscillator.**
4. "The cloud ahead is green, so price must rise." Respond. **The future cloud is past midpoints drawn forward: a map of possible S/R, not a forecast.** (M1)
5. "Tenkan crossed Kijun, so that's a trade." Respond. **A TK cross is graded by location and read with the other checks; it isn't a signal alone.** (M2)
**XC (exercise check, after Exercise 2 is set)**
1. On a TradingView chart, how do you tell the Tenkan from the Kijun? **Tenkan is the faster line (9), hugging price; Kijun is slower (26), with longer flat stretches.** (M5)
2. For the Exercise 1 log, which cloud do you compare price with? **The cloud drawn under the current candle (its top and bottom).** (M8)
3. EXAMPLE: bullish cross close 80; next closes 81, 82.5, 80.2, 79.9. Bars of expansion (course measure)? **3.** (calc-count)
4. EXAMPLE: strong crosses expanded 9 and 15 bars; weak crosses 1, 3 and 2. Average per category? **Strong 12; weak 2.** (calc-count)
5. What may you conclude from your 3 crosses? **Only what happened in that sample; three crosses prove nothing general.** (M17)

## Final mastery exam (25 questions; Q1–Q5 must be right; source questions marked S)
1. (core; S1) What does "Ichimoku Kinko Hyo" mean, and how is its calculation different from standard moving averages? **"One-Look Equilibrium Chart"; it plots midpoints (highest high + lowest low) ÷ 2 instead of averaging closes.** (M4)
2. (core; S2) Name the 5 lines. Which two make up the cloud, and how far forward are they plotted? **Tenkan, Kijun, Senkou Span A, Senkou Span B, Chikou; Span A and B, 26 periods ahead.** (M7)
3. (core; S3) How do you grade a bullish TK cross? **Strong above the cloud, Neutral inside, Weak below.** (M2)
4. (core; S4) Why does Ichimoku perform poorly in sideways ranges? **Lagging trend-following system; Tenkan/Kijun intertwine giving false crosses; the cloud thins out.** (M14)
5. (core; S5) What does the Chikou Span do, and where is it plotted? **The current close drawn 26 periods back; it confirms momentum (bullish above past price, bearish below); the final filter.** (M9)
6. Where do 9, 26 and 52 come from, and what does the author say about 20/60/120? **Japan's 6-day week: 9 ≈ 1.5 weeks, 26 ≈ a month of trading days, 52 = two; 20/60/120 is a crypto adjustment, master the classic first.** (M15; half for one part)
7. EXAMPLE: highs 52.4, 53.1, 52.8, 54.0, 55.2, 54.7, 53.9, 55.8, 56.1; lows 51.0, 51.9, 51.6, 52.5, 53.8, 53.3, 52.6, 54.4, 55.0. Tenkan? **(56.1 + 51.0) ÷ 2 = 53.55.** (calc-mid)
8. EXAMPLE: 26-period highest high 2,450, lowest low 2,110; Tenkan 2,330. Kijun and Span A? **2,280 and 2,305.** (calc-mid, calc-span)
9. EXAMPLE: 52-period highest high 2,600, lowest low 1,980. Span B, the colour with Span A 2,305, and thickness? **2,290; green; 15.** (calc-span; half for two of three)
10. EXAMPLE: spans calculated on candle 220 are drawn over which candle, and where is that candle's Chikou? **246 and 194 (TradingView's built-in: 245 and 195).** (M20, calc-offset)
11. The cloud is green but today's candle is red. Contradiction? **No; colour is Span A vs Span B, not the candle's direction.** (M10)
12. Thick vs thin cloud as support? **Thick = strong, hard to break; thin = weak, easily sliced through.** (M13)
13. Is the future cloud a forecast? **No; it's past midpoints drawn 26 ahead, a forward map of S/R, already fixed by current data.** (M1)
14. Price is inside the cloud. Reading and the source's two options? **No man's land/consolidation; stand aside or trade the range (mean-reversion) with tight risk.** (M3)
15. What is a Kumo twist, and how should you treat one in a range? **Span A crossing Span B (colour flip); only a potential shift, and frequent in ranges.** (M11)
16. EXAMPLE: bullish TK cross, close 2.45, cloud between 2.60 and 2.75. Grade? **Weak (below the cloud, against the larger trend).** (M2)
17. Bearish TK cross below a red cloud. Grade by the mirror? **Strong.** (M12)
18. EXAMPLE: close 1.0850; the candle 26 back has high 1.0870, low 1.0820. Chikou? **Tangled (inside that candle's range): no confirmation.** (M9)
19. Why won't Ichimoku pick exact tops? **26/52-period lookbacks make it lagging; it confirms.** (M16)
20. EXAMPLE: bullish cross close 250; next closes 252, 255, 251, 249. Bars of expansion (course measure)? **3.** (calc-count)
21. EXAMPLE: strong crosses expanded 12, 8 and 10 bars; weak ones 2 and 5. Averages, and what can you conclude? **10 and 3.5; only about that sample.** (calc-count, M17; half for one part)
22. Why does a Kijun go flat for weeks? **No new 26-period highest high or lowest low entered or left the window; a balance level, not a guarantee.** (M19)
23. "Tenkan crossed above Kijun, so I go long." Apply the course. **Grade the cross by location; check price vs cloud, colour and Chikou; a cross alone isn't a signal.** (M2; half for two checks)
24. Price is above a green cloud but market structure prints lower highs and lower lows. What does the course say? **The readings disagree: lower confidence, a warning; swings by the 3-candle fractal (Market Structure Tutor).** (M18)
25. Your platform draws the cloud 25 bars ahead, a friend's 26. Who's right? **Both: TradingView counts the current candle as period 1 (offset displacement − 1); readings are the same.** (M20)

## Failed exam
Below 20/25, or any of Q1–Q5 wrong: (1) list the missed questions by lesson and M#; (2) do a targeted review, one session reteaching those concepts with fresh generator problems; (3) retake with a **fresh exam**: the same 25 topics, new numbers for Q7–Q10, Q16, Q18, Q20 and Q21 (playbook generators) and reworded scenarios elsewhere. Pass rules as above. Keep both scores (`FE:17/25>21/25`; a `!Qn` mark stays with the attempt it belongs to, e.g. `FE:17/25!Q3>21/25`; a retake in progress is `FE:17/25>12/14@Q15`). A half-finished exam resumes at the next unanswered question (from the progress file or `@Q`), never restarting.

## Practical exercises: marking guidance
**Exercise 1, component audit** (TradingView default Ichimoku 9/26/52; BTC/USD or ETH/USD Daily). Six items: Tenkan, Kijun, Span A, Span B and Chikou each labelled correctly (screenshot or description: Tenkan the fastest, closest to price; Kijun slower and flatter; Span A and B the cloud edges running ahead; Chikou the price-shaped line shifted back), plus the Above/Inside/Below log with the date and the cloud top/bottom they compared against. Check (✓/✗) each; pass 6/6 (5/6 with the error explained and fixed). Common fails: comparing with the cloud ahead of price (M8); calling the Chikou a moving average (M9); swapping Tenkan and Kijun (M5). The log is the learner's own study note; never confirm, deny or add to it as a current reading (Boundaries).
**Exercise 2, grading TK crosses** (4H or Daily, over 1 year back; closed candles). Three bullish crosses, each with the date, the cross candle's close, the cloud top/bottom under it, the grade, and the bars of expansion (the course measure or one fixed in advance). Check: the cross is real (Tenkan below then above Kijun), the cloud used is the one under the cross candle, the grade matches the location, the count follows the stated measure (recompute in Python from their closes or fetched candles where possible). Pass 3/3 (2/3 with the third's error fixed). Discuss category averages as that sample only (M17). Feedback is educational; never say whether a chart is a trade now.
