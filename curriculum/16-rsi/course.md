# RSI course content
Source: "Mastering the Relative Strength Index (RSI): Extremes, Midpoint Regimes, Divergences & Failure Swings", based on CryptoCred's video "Technical Analysis Series - Relative Strength Index (RSI)" (referred to below as "the author" or "the lecture"). Course text follows the source faithfully; video timestamps are omitted. **[Tutor]** marks teaching aids added for this tutor (formula sheet, worked numbers, fact-check notes, glossary, teaching order), not source content. Every number in [Tutor] notes is checked in Python (if missing, recompute in Python before stating).

**[Tutor] Historical case studies.** Every chart in the lecture is a past chart used to illustrate a concept, never a current setup: ETH/BTC 4H and LTC/BTC 4H (70/30 crosses), USD/JPY Daily (50-line consolidation), BTC/USD Daily (bull and bear regimes, correction depths), BTC/USD $12,000–$12,500 → $15,300 (RSI trendline break), ARK Daily (RSI channel breakdown), ZEC Weekly (standard bullish divergence), BTC/USD $18,000 top (standard bearish divergence), OMG 2-Day (hidden bearish divergence), a symmetrical triangle (hidden bullish divergence), USD/KRW 2-Day (top failure swing). They come from roughly the 2020 era; the source gives no exact dates, so never state one. Always say "in this historical example". For today's charts, the learner shares them for a chart review (playbook Boundaries: Chart review policy); never invent a price or an RSI value.

**[Tutor] Shared definitions (from sibling tutors; not redefined here).**
- Swing high / swing low = 3-candle fractal: a candle whose high is above the highs of the candles either side (mirror for lows). Higher High / Higher Low (HH/HL) = uptrend, Lower High / Lower Low (LH/LL) = downtrend, market structure breaks and swing filters: as **Market Structure Tutor** teaches them. In this course the same fractal rule is used to pick swing points on price *and* on the RSI line.
- Timeframes (what a 4H or Daily candle is, higher timeframe HTF vs lower timeframe LTF, native timeframe): **Time Frames Tutor**. Reading HTF context before LTF execution: **Top-Down Approach Tutor**.
- R multiple = reward ÷ risk, where risk = |entry − stop| and reward = |target − entry|; 1R = one unit of initial risk. Stops and position sizing in depth: **Risk Management Tutor**. This course only uses R to score audits and reviews.
- Horizontal support/resistance, Fibonacci retracements and trendlines on price: **Horizontal Support/Resistance Tutor** and **Market Structure Tutor**; candle patterns: **Candlestick Charts Tutor**.
This course uses those terms at the level the source does.

**[Tutor] Teaching order.** L1 §1.1→1.3; L2 §2.1→2.3 (cross back before the trend rule); L3 §3.1→3.3; Exercise 1 is set after the L3 mini quiz; L4 §4.1 (three uses one at a time); L5 definition, then the four types in the order standard bullish, standard bearish, hidden bullish, hidden bearish, then the summary table; L6 top then bottom failure swing; Exercise 2 is set after the L6 mini quiz; L7 §7.1→7.3; then the final exam (quiz.md). The source's six exam questions are inside the final exam. The Formula sheet is taught in L1 §1.1 (optional for maths-anxious learners: the idea, not the arithmetic, is examined).

# Lesson 1: RSI Fundamentals, Period Settings & Structural Limitations
## 1.1 What Is the RSI?
- RSI = Relative Strength Index, developed by J. Welles Wilder: a bounded momentum oscillator (0 to 100) measuring the speed and change of price movements.
- Scope distinction: standard RSI is distinct from Stochastic RSI, standard Stochastics and MACD. This course is about standard RSI only.
- Why most traders underutilise it: retail analysis in crypto stops at "RSI oversold (<30) pointing up, or overbought (>70) pointing down". The author's view: relying purely on basic overbought/oversold leaves 80% of the indicator's analytical capability on the table. (**[Tutor]** this is the author's claim to motivate the course, not a measured figure; see F2.)
**[Tutor] How the number is made (formula sheet below).** RSI compares the average size of up-closes with the average size of down-closes over the period. Bigger average gains than losses → RSI above 50; the reverse → below 50; all gains → 100; all losses → 0.

## 1.2 Period Settings & Data Requirements
- Data history: like all statistical oscillators, RSI is more reliable with sufficient history. Brand-new low-cap altcoins on high timeframes may lack enough bars for clean readings.
- Period length (default 14): 14 is the industry standard, used by the author and most participants.
- Lower period (7 or 9): more sensitive, more frequent overbought/oversold signals, for aggressive scalping.
- Higher period (21 or 25): smoother, less noise, fewer and slower macro signals.
**[Tutor] Period demo (EXAMPLE, in rsi_check.py).** A price that alternates +1/−1 for 30 bars, then rises +2 three bars in a row. After the third up bar: RSI(7) = 75.3 (overbought), RSI(14) = 65.8, RSI(21) = 61.6. Same prices, three readings: a shorter period reacts more.

## 1.3 Core Limitations (The Trending Market Trap)
- False signals in isolation: RSI is not a magic money printer. Acting blindly on every oscillator cross without price-action confluence will generate losing trades.
- Irrational persistence in strong trends: in parabolic bull markets (like Bitcoin), RSI can stay overbought (>70) for weeks or months while price keeps doubling; in brutal bear markets RSI can stay oversold (<30) for ages while price keeps crashing. Never attach religious conviction to overbought/oversold readings against a runaway trend.

# Lesson 2: Signal Framework 1 — Overbought (70) & Oversold (30) Crosses
## 2.1 Thresholds & John Murphy's Regime Adjustment
- Overbought (>70): upward momentum has reached an extended extreme. Oversold (<30): downward momentum has reached an extended extreme.
- John Murphy: in strong bull markets raise the overbought threshold to 80; in strong bear markets lower the oversold threshold to 20, to account for trend skew.

## 2.2 Trade the CROSS BACK Inside (Not the Initial Touch!)
Beginners lose money by shorting the moment RSI touches 71 or buying the moment it touches 29. That is NOT the signal. Wait for RSI to cross back out of the extreme zone.
```
 RSI
 80 |        /\  peak (e.g. 77-80)
 70 |-------/--\-------  cross from ABOVE 70 to BELOW 70 = SHORT TRIGGER
    |      /    \        ("less overbought": bears waking up)
 30 |--\------/--------  cross from BELOW 30 to ABOVE 30 = LONG TRIGGER
    |   \/  trough (e.g. 18)   ("less oversold": bulls stepping in)
```
- Bullish signal (Long entry / Short exit): RSI crosses from below 30 to above 30. Why: crossing back above 30 proves the asset is becoming less oversold, buyers are stepping in. Use it to open a Long or take profit on a Short.
- Bearish signal (Short entry / Long exit): RSI crosses from above 70 to below 70. Why: upward momentum is waning, sellers are taking control; open a Short or close a Long.
**[Tutor] Worked example (EXAMPLE, rsi_check.py).** RSI by bar: 62, 68, 73, 77, 80, 76, 71, 69, 64. First touch above 70 = bar 3 (73) → not the signal. Peak = bar 5 (80). Short trigger = bar 8, the first reading back below 70 (69). Mirror: 41, 35, 29, 24, 18, 22, 27, 31, 36 → first touch below 30 = bar 3, trough bar 5 (18), long trigger bar 8 (31). With Murphy's 80 in a strong bull market: 70.5, 76, 82, 85, 81, 78, 74 → trigger bar 6 (78 is the first reading back below 80). Convention: "cross back" is judged on readings (bar closes); a reading of exactly 70 or 30 has not crossed yet, so tutor problems avoid exact threshold values.

## 2.3 The Trend Filter for 70/30 Signals (historical chart walkthroughs)
Notation used in the lecture: "overbought <70 cross" = RSI crossing from above 70 back below 70; "oversold >30 cross" = RSI crossing from below 30 back above 30.
- ETH/BTC 4H (historical): the dominant trend was a bearish downtrend (LH + LL). Worked: overbought <70 short crosses: crossing down from 77 and 80 back below 70 caught massive multi-week collapses. Failed: counter-trend oversold >30 long crosses; buying the first cross above 30 in the downtrend stalled below 40 and got stopped out. (Only extreme capitulation readings of 18 and 7 later produced bounces.)
- LTC/BTC 4H (historical): bullish uptrend. Worked: oversold >30 long crosses aligned with the uptrend rode to extreme 90 RSI peaks. Shorting early overbought readings in an uptrend is dangerous until momentum truly exhausts.
- **The 70/30 Trend Rule:** in an uptrend prioritise oversold (<30 to >30) buy signals; in a downtrend prioritise overbought (>70 to <70) sell signals.

# Lesson 3: Signal Framework 2 — The Midpoint (50) Line (Bias, Consolidation & Reversals)
Most traders ignore the middle of the RSI box. Plot a horizontal line at 50.0 (the source's shortcut is Alt + H on TradingView); it works best on 4H and Daily to avoid low-timeframe chop. Three macro diagnostics:
## 3.1 Use Case 1: Consolidation Regimes (USD/JPY Daily, historical)
- When RSI repeatedly slices back and forth across 50, spending roughly equal time slightly above and below 50 without reaching 70 or 30, the market is in sideways consolidation.
- Historical proof: inside a multi-month horizontal box on Dollar-Yen, RSI chopped flatly across 50. Expansion follows consolidation, so prolonged 50-line chop alerts you to an imminent range breakout.
## 3.2 Use Case 2: Dominant Bullish vs Bearish Bias (BTC/USD Daily, historical)
- Visual eyeball test: zoom out on 4H/Daily and see which side of 50 holds the overwhelming majority of RSI action.
- Bulls in control: during Bitcoin's macro bull run (from mid-November onward in the lecture's chart), virtually 95% of RSI peaks and troughs lived between 50 and 80+, with only tiny brief wicks below 50.
- Bears in control: when Bitcoin rolled into a downtrend the regime flipped: the vast majority of RSI action below 50, rallies repeatedly failing to reclaim 50.
## 3.3 Use Case 3: 50 as Dynamic S/R & Measuring Correction Depth
- 50 is dynamic support in an uptrend and dynamic resistance in a downtrend. In a strong uptrend, pullbacks repeatedly bounce off RSI 50 to launch the next leg.
- Correction depth gauge (BTC/USD Daily, historical): when an uptrend loses RSI 50 as support, how far RSI drops below 50 correlated with the severity of the price drop in the lecture's chart:
  - Shallow RSI 50 test/hold: price dipped only −11% before a new all-time high.
  - Minor breach just below 50: moderate −21% to −23% pullbacks.
  - Deep violation of 50 down to oversold (30): massive −30% to −43% macro corrections.
- Execution: open Longs (or close Shorts) when RSI crosses from below 50 to above 50 and holds it as support; open Shorts (or close Longs) when RSI loses 50 and rejects it as resistance.
**[Tutor] Reading the depth numbers.** They are the lecture's observations on one BTC/USD Daily chart, not rules or forecasts. Teaching bands used in tutor problems (not in the source, which gives no exact cutoffs): RSI low ≥ 50 = "held"; 40 to under 50 = "minor breach"; under 40, toward 30 = "deep breach". Drawdown % = (low − high) ÷ high × 100, e.g. EXAMPLE 20,000 → 17,800 = −11.0%; 20,000 → 15,600 = −22.0%; 20,000 → 12,000 = −40.0%.
**[Tutor] "Cross and hold" example (EXAMPLE).** RSI 44, 47, 49, 52, 55, 51, 53, 58: crosses above 50 at bar 4, pulls back to 51 (stays above 50) at bar 6, turns up at bar 7 = held as support. Versus 44, 47, 49, 52, 55, 48, 45: lost 50 again at bar 6 = no hold.
**[Tutor] Regime fraction.** The share of RSI readings above 50 in a window. Exercise 1 uses ">85% of RSI action above 50" for a bullish regime. Tutor mirror for bearish: under 15% above 50. Tutor band for consolidation: 40–60% above 50 and no reading beyond 70 or 30. Anything else = mixed/transitional. Worked (20 Daily readings each, EXAMPLE): 19 of 20 above 50 = 95% → bullish; 10 of 20 = 50% with max 56, min 44 → consolidation; 1 of 20 = 5% → bearish.

# Lesson 4: Signal Framework 3 — RSI Trendlines & Channels
## 4.1 RSI as a Line Chart
RSI is a continuous line of closing values, so you can draw trendlines, channels and triangles on it as on price. Three uses:
- **Trend direction (HL/LH sequences):** an ascending trendline across higher lows on RSI confirms a bullish recovery, and gives confluence support when price pulls back to its own trendline at the same time.
- **Early trend reversals (BTC/USD $12,500 → $15,300, historical):** while Bitcoin hovered around $12,000–$12,500, RSI was capped by a clean descending resistance trendline (lower highs). When RSI broke above it, the bearish momentum regime was invalidated and Bitcoin went from $12,500 to $15,300.
- **Confirming pattern breakouts/breakdowns (ARK Daily channel, historical):** RSI formed a textbook multi-month ascending channel, bouncing off the lower RSI boundary four consecutive times. On the fifth touch RSI broke down through the lower channel line, confirming a structural breakdown that preceded a massive multi-month collapse in ARK's price. (Similarly, if price and RSI both coil in symmetrical triangles, an RSI triangle breakdown confirms the price breakdown is genuine rather than a fakeout.)
**[Tutor] Trendline arithmetic (EXAMPLE).** Line value at bar x = y1 + (y2 − y1) × (x − x1) ÷ (x2 − x1). RSI lower highs 68 (bar 2) and 59 (bar 8): the line falls 1.5 per bar, so at bar 12 it sits at 53.0; an RSI reading of 56 there is above the line = a break. RSI higher lows 32 (bar 3) and 41 (bar 9): at bar 13 the line is 47.0; a reading of 44 is below = a breakdown. Anchor lines on RSI swing points (3-candle fractal on the RSI line).
**[Tutor] Price move.** $12,500 → $15,300 is +22.4% (historical example).

# Lesson 5: Signal Framework 4 — RSI Divergences (Standard vs Hidden)
Wilder explicitly said divergences are the single most indicative characteristic of RSI.
## 5.1 What Is a Divergence?
RSI prints a swing structure that disagrees with price, revealing momentum exhaustion or hidden strength before price turns. Two families: **Standard (Regular) = reversal/exhaustion; Hidden = continuation.**
1. **Standard Bullish:** price Lower Low, RSI Higher Low. Bearish exhaustion / bottom reversal: sellers pushed to a marginal new low with weaker downward momentum. Case (historical): ZEC Weekly, price made a LL while the oscillator made a HL, igniting a massive macro reversal upward.
2. **Standard Bearish:** price Higher High, RSI Lower High. Bullish exhaustion / top reversal: buyers pushed to a new high but velocity is dying; don't FOMO the top. Case (historical): the BTC/USD $18,000 top call: HH at $18k while RSI, Momentum and the Ultimate Oscillator all printed LH.
3. **Hidden Bullish:** price Higher Low, RSI Lower Low. Uptrend continuation: the oscillator fully reset to a lower low while price held a structural HL, coiling for a breakout. Case (historical): a symmetrical triangle pre-breakout, price HL inside the triangle while RSI LL, signalling an explosive upside breakout before the apex.
4. **Hidden Bearish:** price Lower High, RSI Higher High. Downtrend continuation: the oscillator worked off oversold by making a HH, yet price only made a weak LH. Case (historical): OMG 2-Day, price LH while RSI HH, triggering the next major leg down.
**[Tutor] Summary table.**
| Type | Price | RSI | Meaning | Compares |
|---|---|---|---|---|
| Standard bullish | LL | HL | reversal up | two swing lows |
| Standard bearish | HH | LH | reversal down | two swing highs |
| Hidden bullish | HL | LL | uptrend continues | two swing lows |
| Hidden bearish | LH | HH | downtrend continues | two swing highs |
Memory hook [Tutor]: in a **standard** divergence *price* makes the extreme (new low/high); in a **hidden** divergence *RSI* makes the extreme. Bullish types compare lows; bearish types compare highs.
**[Tutor] Drawing it right.** Mark two price swing points with the 3-candle fractal (both lows or both highs, never a low against a high), then read RSI at those same candles. EXAMPLE: lows 105, 102, 98, 101, 103, 100, 96, 99, 104 → swing lows at bars 3 (98) and 7 (96); RSI there 29 and 34 → price LL, RSI HL = standard bullish. EXAMPLE pairs: lows price 50 → 54, RSI 38 → 31 = hidden bullish; highs price 200 → 210, RSI 78 → 66 = standard bearish; highs price 80 → 74, RSI 55 → 63 = hidden bearish; lows price 100 → 95 with RSI 30 → 26 = no divergence (they agree).

# Lesson 6: Signal Framework 5 — RSI Failure Swings (Top & Bottom)
Also originated by Wilder. Pure oscillator market-structure reversals at the 70 and 30 boundaries; they overlap with divergences, and confirm a trend has run out of steam without price reference points.
## 6.1 Top Failure Swing (Bearish; USD/KRW 2-Day, historical)
- Step 1: during an uptrend RSI surges above 70 to an initial overbought peak, then pulls back to a local reaction trough (the **Fail Point**).
- Step 2: RSI rallies again but fails to exceed the prior peak (a Lower High on RSI).
- Step 3 (trigger): on the ensuing drop, RSI breaks below the reaction trough (Fail Point) from Step 1.
- Execution: breaking that prior RSI trough is the mechanical Short trigger (or Long exit). On the historical USD/KRW 2-Day chart it captured a macro collapse to oversold.
## 6.2 Bottom Failure Swing (Bullish) — the exact inverse at the 30 boundary
- Step 1: during a downtrend RSI plunges below 30 to an oversold trough, then bounces to a local reaction peak (the **Fail Point**).
- Step 2: RSI drops back toward/into oversold but fails to set a new low (a Higher Low on RSI).
- Step 3 (trigger): on the ensuing bounce, RSI breaks above the Fail Point peak from Step 1.
- Execution: breaking that prior RSI peak is the mechanical Long trigger, confirming the bottom and launching a trend reversal.
**[Tutor] One sequence to remember (see F1).** Peak/trough 1 (beyond 70/30) → Fail Point (the reaction trough/peak) → failed second peak/trough (doesn't exceed the first) → **break of the Fail Point = trigger**. The second peak or trough may sit on either side of 70/30; what matters is that it fails to exceed the first. Nothing triggers at the first peak, at the Fail Point, or at the second peak.
```
 top failure swing (RSI only)          bottom failure swing (RSI only)
 78  P1                                 34 ....F.... fail point
 75      P2                             30 -------------
 70 ---/\--/\-----                      25        T2
 66 ...F....\.. fail point              22  T1
             \ 64 = trigger (break of F)            36 = trigger (break of F)
```
**[Tutor] Worked example (EXAMPLE, rsi_check.py).** Top: 65, 72, 78, 74, 66, 70, 75, 71, 68, 64, 58 → P1 bar 3 (78), Fail Point bar 5 (66), P2 bar 7 (75 < 78), trigger bar 10 (64, first reading below 66). Bottom: 35, 28, 22, 26, 34, 30, 25, 29, 33, 36, 41 → T1 bar 3 (22), Fail Point bar 5 (34), T2 bar 7 (25 > 22), trigger bar 10 (36). If the second peak exceeds the first (e.g. 72, 78, 66, 81), there is no top failure swing.

# Lesson 7: Synthesis — Timeframe Alignment & Multi-Tool Confluence (section numbers [Tutor])
## 7.1 Match the RSI timeframe to the trade horizon
- Multi-day swing trade → Daily, 2-Day, 3-Day or Weekly RSI (divergences and failure swings carry massive structural weight there, as mastered by high-timeframe divergence traders such as one the author names, Andrew), not 1H.
- Short-term intraday scalp → intraday RSI (4H/1H/15m), except 50-midpoint regime analysis, which stays on 4H and Daily to avoid chop.
## 7.2 Combine RSI signals internally
Combine multiple RSI signals; don't silo the five tools (70/30 crosses, the 50 line, trendlines/channels, divergences, failure swings). **A+ signal example:** a Standard Bullish Divergence at the 30 line forms a Bottom Failure Swing, breaks its descending RSI trendline, and reclaims the 50 midpoint as support.
## 7.3 Combine with external price-action confluence
Use the price-action toolkit from the series' earlier modules (1–16). Bullish: price drops into a 0.618 Fibonacci retracement + horizontal support while printing an RSI bullish divergence + bottom failure swing. Bearish: price rallies into major horizontal resistance/trendline while printing an RSI bearish divergence, warning that a breakout is unlikely and priming a short fade.
**[Tutor]** The earlier modules map to sibling tutors (Market Structure, Horizontal Support/Resistance, Time Frames, Top-Down Approach, Risk Management, Candlestick Charts and others); see the playbook Handoffs.

# Practical Assignments
### Exercise 1: Configure the RSI workspace & audit the 50 midpoint
Open TradingView, add the standard 14-period RSI, and plot a line at 50.0 in the indicator pane (the source uses Alt + H). On BTC/USD Daily, scroll back 2 years and box out: one **Bullish Regime** (>85% of RSI action above 50, with 50 used as dynamic bounce support); one **Consolidation Regime** (RSI chopping across 50); one **Bearish Regime** (RSI broke below 50 and rejected 50 as resistance).
**[Tutor]** Recent TradingView versions may already show a 50 middle band in the RSI's style settings; if so, use that. Any past 2-year window is fine; it is historical study, not a current call.
### Exercise 2: 4-Divergence & Failure Swing scavenger hunt
On a 4H, 1D or 2D crypto chart, draw trendlines on price and RSI and screenshot one historical example of each: Standard Bullish Div (price LL vs RSI HL); Standard Bearish Div (price HH vs RSI LH); Hidden Bullish Div (price HL vs RSI LL); Hidden Bearish Div (price LH vs RSI HH); and one Top or Bottom Failure Swing (mark Peak/Trough 1, the Fail Point neckline, Peak/Trough 2, and the exact trigger across the Fail Point).

# Source Mastery Exam (Knowledge Check) with model answers
1. Why is shorting the moment RSI touches 70 (or buying the moment it touches 30) a mistake, and what is the actual trigger? **In strong trends RSI can stay above 70 / below 30 for extended periods while price continues. The trigger is the cross BACK inside: Long (or close Shorts) when RSI crosses from below 30 to above 30 (less oversold, buyers stepping in); Short (or close Longs) when it crosses from above 70 to below 70.**
2. How should the dominant trend filter 70/30 crosses, and what adjustment does John Murphy suggest? **Trade 70/30 crosses with the dominant trend: uptrend → take oversold (>30) buys and ignore counter-trend overbought shorts; downtrend → take overbought (<70) sells and be extremely cautious with oversold buys. Murphy: thresholds of 80 in bull markets, 20 in bear markets.**
3. Three diagnostic uses of the RSI 50 midpoint, and why 4H and Daily only? **(1) Consolidation (RSI chops across 50); (2) bullish vs bearish bias (which side holds the majority of RSI action); (3) trend reversals and correction depth (50 as dynamic support in an uptrend / resistance in a downtrend; the depth of the drop below 50 gauges the severity of the correction). Restricted to 4H/Daily because lower timeframes whip across 50 constantly, making everything look like noisy consolidation.**
4. Define price vs oscillator for all four divergences, and whether each is reversal or continuation. **Standard Bullish (reversal up): price LL, RSI HL. Standard Bearish (reversal down): price HH, RSI LH. Hidden Bullish (continuation up): price HL, RSI LL. Hidden Bearish (continuation down): price LH, RSI HH.**
5. Walk through the anatomy of a Bottom Failure Swing and identify where the Long triggers. **(1) RSI drops below 30, forms a trough, bounces to a local reaction peak (Fail Point); (2) RSI pulls back toward/below 30 but fails to make a lower low (Higher Low); (3) RSI rallies and breaks above the Fail Point peak from Step 1, which triggers the Long.** (The source's exam calls this 3-step; see F1.)
6. How did the ARK Daily chart show the power of drawing patterns/channels on RSI? **RSI traded inside a clean multi-touch ascending channel where every touch of the lower RSI channel line produced a price bounce. When RSI broke down through its lower channel support, it confirmed a structural momentum breakdown and was followed by a massive multi-month downtrend in price.**

# [Tutor] Fact-check notes (numbers verified in Python, rsi_check.py)
Flags are teaching notes; the source's claims are kept as written above.
- F1 **3 steps vs 4 steps.** Lesson 6's heading calls the top failure swing a "4-step sequence" but lists Steps 1–3 plus Execution; the source exam calls the bottom failure swing "3-step". Same content. Teach one sequence: P1/T1 → Fail Point → failed P2/T2 → break of the Fail Point (trigger). Accept either count in answers.
- F2 **"80% of capability on the table"** is the author's rhetorical estimate, not a measurement. Present it as his claim.
- F3 **95% vs >85%.** The lecture eyeballed "virtually 95% of RSI peaks and troughs" above 50 in one BTC bull run; Exercise 1 uses ">85% of RSI action above 50" as the bar for boxing a bullish regime. Different measures (swing points vs all readings), both the author's observations/thresholds, not statistics.
- F4 **Correction depths (−11%; −21% to −23%; −30% to −43%)** are the lecture's BTC/USD Daily observations from one historical period. They illustrate "deeper RSI breach ↔ deeper correction"; they are not rules, odds or predictions for any other chart.
- F5 **Murphy's 80/20** shifts the thresholds; the cross-back logic stays the same (e.g. a cross from above 80 to below 80).
- F6 **"Without price reference points"** (Lesson 6) means the failure swing is defined on the RSI line alone. Lesson 7 still recommends adding price-action confluence. No contradiction: definition vs best use.
- F7 **Exam Q2 says "ignore" counter-trend overbought shorts; §2.3 says they are "dangerous until momentum truly exhausts".** Both mean: deprioritise counter-trend 70/30 signals.
- F8 **Platform differences.** RSI uses Wilder smoothing, so a value depends slightly on how much history was loaded. The start-point effect shrinks by a factor of 13/14 per bar: after 50 bars it is about 2.5% of the original gap, after 100 bars about 0.06%. Different data feeds (exchanges) also give slightly different closes. Small differences between platforms are normal.
- F9 **Historical percentages.** $12,500 → $15,300 = +22.4%. The lecture's charts are historical; no dates are given in the source.
- F10 **Author statements, not statistics:** "80%", "virtually 95%", ">85%", the correction-depth bands, "massive", "vast majority". Wilder's "most indicative characteristic" is the author's report of Wilder's view.
- F11 **[Tutor] Beyond the source (optional further reading only).** Other authors (e.g. Andrew Cardwell, Constance Brown) wrote about RSI ranges shifting with the trend, similar in spirit to Murphy's adjustment and the 50-line regimes. Not part of this course or its exam; give no figures from them.

# [Tutor] Formula sheet (Wilder RSI; EXAMPLE numbers, all in rsi_check.py)
- Change = close − previous close. Gain = the change if positive, else 0. Loss = minus the change if negative, else 0.
- Seed (first value): average gain = sum of the first 14 gains ÷ 14; average loss = sum of the first 14 losses ÷ 14. You need 15 closes (14 changes) for the first RSI.
- Wilder smoothing after that: new average gain = (previous average gain × 13 + today's gain) ÷ 14; same for losses. (Equivalent to an exponential average with weight 1/14.)
- RS = average gain ÷ average loss. **RSI = 100 − 100 ÷ (1 + RS)**, which is the same as 100 × average gain ÷ (average gain + average loss). If average loss = 0, RSI = 100.
- Reverse: RS = RSI ÷ (100 − RSI). RSI 50 ↔ RS 1; RSI 70 ↔ RS 2.33; RSI 30 ↔ RS 0.43; RSI 80 ↔ RS 4; RSI 20 ↔ RS 0.25.
- **Worked example (14-period).** Closes: 100, 101, 103, 102, 103, 106, 104, 105, 107, 106, 107, 105, 107, 108, 107. Changes: +1, +2, −1, +1, +3, −2, +1, +2, −1, +1, −2, +2, +1, −1. Gains sum 14 → average gain 1.0; losses sum 7 → average loss 0.5. RS = 2.0 → RSI = 100 − 100 ÷ 3 = **66.67**. Next close 109 (+2): average gain = (1.0 × 13 + 2) ÷ 14 = 1.0714; average loss = (0.5 × 13 + 0) ÷ 14 = 0.4643; RS = 2.3077 → **RSI 69.77** (still not above 70). Next close 106 (−3): average gain 0.9949, average loss 0.6454 → **RSI 60.65**.
- Drawdown % = (low − high) ÷ high × 100. Regime fraction = readings above 50 ÷ all readings. Trendline value: see L4.

# [Tutor] Glossary
RSI: Relative Strength Index, Wilder's 0–100 momentum oscillator. Momentum: the speed of price change. Oscillator: an indicator that swings inside fixed bounds in a separate pane under the chart. Period: how many bars RSI averages over (default 14). Overbought / oversold: RSI above 70 / below 30 (80/20 in strong trends per Murphy). Cross back (inside): RSI returning from beyond 70/30 to inside the 30–70 band; the 70/30 signal. Midpoint: the 50 line. Regime: which side of 50 holds most RSI action (bullish, bearish, consolidation). Dynamic support/resistance: 50 acting as a floor in uptrends / ceiling in downtrends. Correction depth: how far price fell in a pullback. RSI trendline/channel: lines drawn on the RSI line itself. Divergence: price and RSI swings disagree. Standard (regular) divergence: reversal warning. Hidden divergence: continuation signal. Failure swing: Wilder's RSI-only reversal pattern at 70/30. Fail Point: the reaction trough (top) or reaction peak (bottom) between the two RSI swings; its break is the trigger. Confluence: several independent reasons agreeing. Stochastic RSI: the stochastic formula applied to RSI values, a different, faster indicator (not taught here). Swing high/low, HH/HL/LH/LL, R: see Shared definitions.

# [Tutor] Refreshers
- L1: RSI 0–100, Wilder, momentum; 14 standard, 7/9 faster and noisier, 21/25 smoother; it can stay overbought/oversold for weeks in strong trends.
- L2: wait for the cross back inside (below 70 = short trigger, above 30 = long trigger); Murphy 80/20; with an uptrend favour the longs, with a downtrend the shorts.
- L3: 50 line on 4H/Daily: chop = consolidation; side of 50 = bias; 50 = dynamic S/R; deeper breach ↔ deeper correction (lecture's BTC figures).
- L4: draw lines on RSI: trend, early reversal (break of the RSI downtrend line), confirm price breakouts (ARK channel).
- L5: standard = price makes the extreme (reversal); hidden = RSI makes the extreme (continuation). Compare like with like, on fractal swings.
- L6: P1 → Fail Point → failed P2 → break of the Fail Point = trigger (mirror for bottoms).
- L7: RSI timeframe = trade horizon (50 line on 4H/Daily only); stack RSI signals; add price-action confluence.
