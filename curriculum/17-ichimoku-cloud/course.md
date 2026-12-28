# Ichimoku Cloud course content
Source: CryptoCred's "Technical Analysis Series - Ichimoku Cloud" (referred to below as "the author" or "the lecture"). Course text follows the source faithfully; video timestamps are omitted. **[Tutor]** marks teaching aids added for this tutor (origins of the numbers, worked midpoint examples, offsets, fact-check notes, formula sheet, glossary, teaching order), not source content. Every number in [Tutor] notes is checked in Python (if missing, recompute in Python before stating).

**[Tutor] No current calls.** The lecture teaches concepts without dated case-study charts; every worked number here is an EXAMPLE (hypothetical values) or comes from ICH-SAMPLE, the tutor's synthetic price series (recipe in the playbook). The exercises use the learner's own past charts. Never invent a real price, never state what the cloud says on a market now unless the learner shares that chart for a chart review (playbook Boundaries: Chart review policy), and never as a buy/sell call.

**[Tutor] Shared definitions (from sibling tutors; not redefined here).**
- Swing high / swing low = 3-candle fractal: a candle whose high is above the highs of the candles either side (mirror for lows). Higher High / Higher Low (HH/HL) = uptrend, Lower High / Lower Low (LH/LL) = downtrend, structure breaks: as **Market Structure Tutor** teaches them. Ichimoku does not redefine trend; it gives a second, indicator-based reading to compare with structure.
- Candles (open, high, low, close; what a 4H or Daily candle is): **Candlestick Charts Tutor** and **Time Frames Tutor**. Reading HTF context before LTF execution: **Top-Down Approach Tutor**.
- R multiple = reward ÷ risk, where risk = |entry − stop| and reward = |target − entry|; 1R = one unit of initial risk. Stops and sizing in depth: **Risk Management Tutor**. This course only uses R to score audits and reviews.
- Horizontal support/resistance (S/R): **Horizontal Support/Resistance Tutor**. Here the cloud and Kijun are read as *dynamic* (moving) S/R zones only.
This course uses those terms at the level the source does.

**[Tutor] Teaching order.** L1 §1.1→1.3; L2 §2.1 (Tenkan, Kijun, Span A, Span B, Chikou, one per turn, each with a worked midpoint) → §2.2 Kumo → §2.3 offsets, flat lines and the forward map; L3 §3.1→3.4 in the source's order, then §3.5 the reading order; Exercise 1 is set after the L3 mini quiz; L4 §4.1→4.3; Exercise 2 is set after the L4 mini quiz; then the exercise check (XC) and the final exam (quiz.md). The source's five exam questions are inside the final exam. The formula sheet is taught in L2 (maths-anxious learners: the idea "middle of the range" is what's examined; a calculator is fine).

# Lesson 1: The Philosophy of Ichimoku Kinko Hyo
## 1.1 What is Ichimoku Kinko Hyo?
- Translation: "One-Look Equilibrium Chart."
- Purpose: an all-in-one technical system designed to show, in a single glance, trend direction, momentum, and dynamic support and resistance.
- The core innovation: unlike standard moving averages, which average closing prices, Ichimoku plots **midpoints** (the highest high plus the lowest low over a period, divided by 2). This makes it highly responsive to range expansion and volatility.
**[Tutor] Midpoint vs average (EXAMPLE, in ich_check.py).** Nine candles with highs 102, 104, 103, 106, 108, 107, 105, 109, 110 and lows 98, 100, 99, 101, 103, 102, 100, 104, 105. Midpoint = (110 + 98) ÷ 2 = **104**. The average of their closes (101, 103, 101, 105, 106, 104, 103, 108, 109) is 104.44: a different number from a different idea. The midpoint only changes when a new extreme enters the window or an old one drops out.

## 1.2 Standard vs Crypto-Adjusted Settings
- Traditional (classic) settings: 9 / 26 / 52, built around a 6-day trading week.
- Crypto-adjusted settings: 20 / 60 / 120, used by some to adapt to 24/7 crypto markets.
- The author's advice: master the classic 9/26/52 settings first, as they provide the most universally recognised levels.

## 1.3 [Tutor] Where 9, 26 and 52 come from
- Ichimoku was developed by the Japanese journalist Goichi Hosoda (pen name "Ichimoku Sanjin") from before the Second World War and published in the late 1960s (usually given as 1969). Japan then traded six days a week.
- 9 ≈ a week and a half of trading days (6 × 1.5 = 9). 26 ≈ a month of trading days (about 30 days minus 4 Sundays). 52 = two of those months (2 × 26).
- The 20/60/120 set keeps a similar 1 : 3 : 6 proportion (9 : 26 : 52 is about 1 : 2.9 : 5.8) stretched for markets that never close. Other variants exist (e.g. 10/30/60, 7/22/44); none is proven better. Changing settings changes every line, so learn 9/26/52 first, as the author says (F3).

# Lesson 2: The Five Components & the Kumo (Cloud)
## 2.1 The Five Lines (formulas, classic settings)
1. **Tenkan-sen (Conversion Line):** the 9-period midpoint, (9-period highest high + lowest low) ÷ 2. Short-term fast momentum (fast moving trend).
2. **Kijun-sen (Base Line):** the 26-period midpoint, (26-period highest high + lowest low) ÷ 2. Medium-term trend and equilibrium; the primary dynamic support/resistance line.
3. **Senkou Span A (Leading Span A):** (Tenkan + Kijun) ÷ 2, plotted 26 periods into the future. Forms one boundary of the cloud.
4. **Senkou Span B (Leading Span B):** the 52-period midpoint, (52-period highest high + lowest low) ÷ 2, plotted 26 periods into the future. The thicker, slower boundary of the cloud.
5. **Chikou Span (Lagging Span):** the current closing price plotted 26 periods into the past. Used to confirm trend strength by comparing current price with historical price.
**[Tutor] Worked midpoints (EXAMPLE, in ich_check.py).**
- Tenkan: the 9 candles in §1.1 → (110 + 98) ÷ 2 = **104**. A 10th candle (high 111, low 106) arrives; the window drops candle 1 (low 98), so the lowest low becomes 99 and the highest high 111 → Tenkan = (111 + 99) ÷ 2 = **105**.
- Kijun: 26-period highest high 120, lowest low 92 → (120 + 92) ÷ 2 = **106**.
- Span A: Tenkan 110, Kijun 106 → (110 + 106) ÷ 2 = **108**, drawn 26 periods ahead.
- Span B: 52-period highest high 125, lowest low 85 → (125 + 85) ÷ 2 = **105**, drawn 26 periods ahead.
- That future cloud: Span A 108 above Span B 105 → **green**, thickness 108 − 105 = **3** (about 2.7% of a price of 110).
- Bearish mirror: Tenkan 95, Kijun 99 → Span A **97**; Span B 101 → **red**, thickness **4**.

## 2.2 The Kumo (Cloud)
- Definition: the shaded area between Senkou Span A and Senkou Span B.
- Forward projection: because the spans are plotted 26 periods ahead, Ichimoku provides a forward-looking map of future support and resistance.
- Colour shifts: **green/bullish cloud** when Span A is above Span B; **red/bearish cloud** when Span A is below Span B.
- Thickness: a thick cloud represents strong, highly volatile support or resistance that is hard for price to break; a thin cloud represents weak support/resistance that price can easily slice through.

## 2.3 [Tutor] Offsets, flat lines and the forward map
- **The 26-period shifts.** Spans calculated on candle 100 are drawn over candle 126; the close of candle 100 (Chikou) is drawn at candle 74. So the cloud you see under today's candle was calculated 26 periods ago, and the cloud for the next 26 candles is already fixed by the data you have (it does not repaint as price moves). TradingView's built-in Ichimoku counts the current candle as period 1, so it draws them 25 bar positions away (spans of candle 100 over candle 125; Chikou at candle 75). Both conventions read the same way (F1).
- **Kijun as equilibrium.** Kijun is the middle of the last 26 periods' range, so price far above it is stretched from its recent balance; pullbacks often meet it first (dynamic S/R, not a guarantee). Some traders trail stops along it (Trade Management Tutor owns trade management).
- **Flat lines.** A midpoint line stays flat while no new highest high or lowest low enters or leaves its window. A long flat Kijun or Span B marks a price the range is "balanced" around, and price often reacts there; a flat Span B also gives the future cloud a flat edge (a level to watch, not a prediction).
- **Not a forecast.** The future cloud is a map of where past ranges' midpoints sit, not a prediction of where price goes (M1).

# Lesson 3: The Four Ichimoku Reading Checks
## 3.1 Check 1: Price vs Cloud (macro trend)
- Price above the cloud: bullish macro trend; the cloud acts as dynamic support.
- Price below the cloud: bearish macro trend; the cloud acts as dynamic resistance.
- Price inside the cloud: consolidation, noise or trend uncertainty ("no man's land").

## 3.2 Check 2: Cloud colour & Kumo twists
- Bullish twist: Span A crosses above Span B, turning the future cloud green (signals a potential future trend shift).
- Bearish twist: Span A crosses below Span B, turning the future cloud red.
**[Tutor]** A twist is where cloud thickness is zero, so it shows up as a pinch in the cloud 26 periods ahead. Twists are frequent in ranges and are a "potential" shift only (M11). Cloud colour is the relation of the two spans, not whether today's candle is up or down (M10).
**[Tutor] Twist EXAMPLE (in ich_check.py).** Span A 104, 103, 102, 101 while Span B stays 101.5 → A is above B for the first three values and below on the fourth: a bearish twist at the 4th value (green → red).

## 3.3 Check 3: The TK Cross (Tenkan/Kijun cross), graded by location
The TK cross is the primary momentum trigger in the source. A bullish TK cross (Tenkan crosses above Kijun) is graded by where it happens relative to the cloud:
- **Strong:** occurs above the cloud.
- **Neutral:** occurs inside the cloud.
- **Weak:** occurs below the cloud (a buy signal against the larger macro trend).
**[Tutor]** In this course the TK cross is a momentum event you grade and put in context, never a trade signal on its own (M2). Bearish TK cross (Tenkan crosses below Kijun) = the mirror: strong below the cloud, neutral inside, weak above. Grade with the cloud drawn under the cross candle (M8). EXAMPLE: bullish cross with the close at 130 and that cloud between 118 and 124 → above → **strong**; same cross with the close at 87 and the cloud between 90 and 95 → below → **weak**.

## 3.4 Check 4: Chikou Span (Lagging Span) confirmation
- Bullish confirmation: Chikou above the price candles from 26 periods ago (clear space above).
- Bearish confirmation: Chikou below the price candles from 26 periods ago.
**[Tutor] How to check it (EXAMPLE).** Chikou plots today's close next to the candle 26 periods back, so the check is "today's close vs that candle". Close 112; that candle's high 108, low 103 → above → bullish. Close 105 → between its low and high → tangled (no confirmation). "Clear space" means the Chikou also has no candles just above it (for longs) in the next few bars to its left/right; candles there are obstacles.
- **The purist rule (source):** only consider longs when price is above a green cloud; only consider shorts when price is below a red cloud. When price is inside the cloud, either stand aside or trade the range (mean-reversion) with tight risk management. **[Tutor]** This is the author's filter for study, not a recommendation to trade.

## 3.5 [Tutor] The reading order on one chart (ICH-SAMPLE candle 95)
Close 160.94. (1) Cloud under candle 95: Span A 135.1, Span B 124.145 → price above the cloud. (2) Span A > Span B → green. (3) Tenkan 154.3 above Kijun 149.44: bullish TK alignment (no fresh cross here; a bullish cross in this spot would grade strong). (4) Chikou: close 160.94 vs candle 69 (high 138.94, low 135.86) → above, clear. All four agree: a textbook bullish reading. When checks disagree, the reading is mixed and the course says confidence is lower (and inside the cloud, stand aside or treat as range).

# Lesson 4: Limitations & Best Practices
## 4.1 The lagging nature
- Because Ichimoku relies on 26- and 52-period lookbacks, it is fundamentally a lagging trend-following system. It confirms established trends but will rarely pick exact tops or bottoms.
## 4.2 Choppy & sideways markets
- In tight, sideways ranges, the Tenkan and Kijun constantly intertwine, the cloud becomes thin and flat, and TK crosses generate frequent false signals.
- Best practice: use Ichimoku primarily as a trend filter, not a range oscillator.
**[Tutor] ICH-SAMPLE chop count (in ich_check.py).** In the uptrend (candles 52–109) Tenkan and Kijun never cross. In the 60-candle flat stretch that follows, they cross **6** times (candles 126, 127, 141, 150, 159, 168), and the spans twist 3 times (calculated on candles 159, 166 and 173, so the pinches are drawn over candles 185, 192 and 199).
## 4.3 [Tutor] Common misreadings
- "The cloud predicts where price goes" → it's a map of past midpoints drawn forward (M1).
- "A TK cross is a signal" → it's graded by location and checked against the other three (M2).
- "Inside the cloud is a trend" → inside = no trend / consolidation (M3).
- **Combining with structure:** Ichimoku and market structure answer the same question two ways; agreement (above a green cloud with HH/HL) is context, disagreement is a warning. Swing points use the 3-candle fractal (Market Structure Tutor).

# Practical Assignments
### Exercise 1: Ichimoku component audit
Open TradingView. Add the default Ichimoku Cloud indicator (9, 26, 52) on BTC/USD or ETH/USD Daily. Visually trace and label each of the five lines: which is the fast-moving Tenkan, which is the Kijun, and where the Chikou is plotted. Identify whether current price is trading Above, Inside, or Below the cloud, and log it in your journal.
**[Tutor]** The location log is the learner's own observation for study; if they share the live chart, the tutor may review the reading as a chart review ending with the sign-off, never as a buy/sell call (playbook Boundaries). TradingView's default inputs may show displacement 26 (drawn 25 bars away; F1).
### Exercise 2: Grading TK crosses
Scroll back over 1 year of price action on a 4H or Daily chart. Find 3 bullish TK crosses (Tenkan crossing above Kijun). Classify each as Strong (above cloud), Neutral (inside cloud) or Weak (below cloud). Measure how many bars of trend expansion followed each category.
**[Tutor] Measure used here:** count consecutive closes after the cross candle that stay above the cross candle's close (stop at the first close at or below it). EXAMPLE: cross close 100; next closes 101, 103, 102, 104, 99 → **4** bars. Another measure is fine if fixed before looking. Three crosses describe that sample only.

# Source Mastery Exam (Knowledge Check) with model answers
1. What does "Ichimoku Kinko Hyo" mean, and how is its calculation different from standard moving averages? **"One-Look Equilibrium Chart." It plots midpoints (highest high + lowest low) ÷ 2 instead of averaging closing prices.**
2. Name the 5 lines of Ichimoku. Which two make up the boundaries of the cloud, and how far forward are they plotted? **Tenkan-sen, Kijun-sen, Senkou Span A, Senkou Span B, Chikou Span. Senkou Span A and B form the cloud, plotted 26 periods into the future.**
3. How do you grade the strength of a bullish TK cross? **Strong if above the cloud, Neutral if inside the cloud, Weak if below the cloud.**
4. Why does the Ichimoku Cloud perform poorly in sideways ranges? **It's a lagging trend-following system; in ranges the Tenkan/Kijun intertwine and give false crosses, and the cloud thins out.**
5. What is the function of the Chikou Span, and where is it plotted? **It plots the current close 26 periods back; it confirms momentum: bullish if it is above past price, bearish if below. It serves as the final filter in a trend confirmation.**

# [Tutor] Fact-check notes (numbers verified in Python, ich_check.py)
Flags are teaching notes; the source's claims are kept as written above.
- F1 **25 vs 26.** "Plotted 26 periods ahead/back" counts the current candle as period 1 in TradingView's built-in script (it draws with offset displacement − 1, i.e. 25 bar positions; displacement input 26). Some platforms and textbooks shift a full 26 positions. The reading rules are identical; check the platform when comparing values bar by bar.
- F2 **Dates.** Hosoda's work is usually dated: developed from the 1930s, published in the late 1960s (sources give 1968 or 1969). Not examined beyond "a Japanese journalist, decades of development".
- F3 **Settings.** 20/60/120 is the source's crypto-adjusted set; it is popular, not proven better. Any setting change shifts every line; never mix settings when comparing charts.
- F4 **"Primary momentum trigger" / "buy signal"** are the source's words for the TK cross. This tutor teaches the cross as a graded momentum event within the four checks, not as a trade signal; the purist rule is the author's filter.
- F5 **Chikou wording.** "Above the price candles from 26 periods ago" is checked here as: today's close above that candle's high (bullish), below its low (bearish), otherwise tangled.
- F6 **Thick vs thin.** "Hard to break"/"easily slice through" describe tendencies, not odds. Thickness is |Span A − Span B|; compare it as % of price across assets.
- F7 **Platform differences.** Different exchanges' data, candle close times (crypto daily candles usually close at 00:00 UTC) and the F1 offset give slightly different values. Midpoints need no warm-up beyond 52 + 26 candles of history for a full cloud.

# [Tutor] Formula sheet (classic 9/26/52; EXAMPLE numbers in ich_check.py)
- HH(n) = highest high of the last n candles including the current one; LL(n) = lowest low of the same window. Midpoint(n) = (HH(n) + LL(n)) ÷ 2.
- Tenkan = Midpoint(9). Kijun = Midpoint(26). Span A = (Tenkan + Kijun) ÷ 2, drawn 26 ahead. Span B = Midpoint(52), drawn 26 ahead. Chikou = close, drawn 26 back.
- Cloud colour: green if Span A > Span B, red if Span A < Span B; twist where they cross. Thickness = |Span A − Span B|; as % of price = thickness ÷ price × 100.
- Cloud under candle t = the spans calculated on candle t − 26. Chikou check = close(t) vs candle t − 26.
- First full Ichimoku: Span B needs 52 candles; the cloud under a candle needs 52 + 26 = 78 candles of history.
- Worked set: Tenkan 104 → 105; Kijun 106; Span A 108; Span B 105; green, thickness 3.

# [Tutor] Glossary
Ichimoku Kinko Hyo: "one-look equilibrium chart". Midpoint: (highest high + lowest low) ÷ 2 over a period. Period: how many candles a line looks back over. Tenkan-sen: 9-period midpoint, conversion line. Kijun-sen: 26-period midpoint, base line, equilibrium. Senkou Span A / B: leading spans, the cloud's boundaries, drawn 26 ahead. Chikou Span: lagging span, today's close drawn 26 back. Kumo: the cloud. Kumo twist: Span A and Span B cross, flipping the cloud's colour. Thickness: distance between the spans. TK cross: Tenkan crossing Kijun. Displacement/offset: the 26-period shift. Dynamic S/R: a moving zone price tends to react to. Lagging: confirms after the move has started. Trend filter: a rule for which direction to consider. Swing high/low, HH/HL/LH/LL, R: see Shared definitions.

# [Tutor] Refreshers
- L1: one-look equilibrium; midpoints, not closes; 9/26/52 from the 6-day week; 20/60/120 crypto set; master classic first.
- L2: Tenkan 9, Kijun 26, Span A = (T + K) ÷ 2 and Span B = 52 midpoint both drawn 26 ahead, Chikou = close 26 back; green = A above B; thick = strong, thin = weak.
- L3: price vs cloud → colour/twist → TK cross graded strong/neutral/weak → Chikou vs 26 back; purist rule.
- L4: lagging; chops in ranges; use it as a trend filter, not a range oscillator.
