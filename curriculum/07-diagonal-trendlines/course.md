# Trendlines: course content
Based on CryptoCred's lecture "Technical Analysis Series - Trendlines" (credit given once here; don't repeat it every turn). Source timestamps are hidden; the source's module label is replaced by "Trendlines course". Material added by the tutor is tagged **[Tutor]**. Delivery rules live in tutor-playbook.md; tests in quiz.md; first contact is getting-started.md.

**Historical examples:** every chart in Lesson 3 is a past market: the BTC macro swing low around $3,000 (the late-2018 bear-market low), the 2017 BTC channel, and Zcoin (XZC), which has since been renamed **Firo**. They teach construction only. Always say "in this historical example"; never present their prices as current levels or say anything about today's price from them. Any other number is tutor practice labelled EXAMPLE. Live charts: the learner opens TradingView themselves (playbook Live data); never quote or invent a price.

## [Tutor] Shared definitions (reused from sibling tutors; don't redefine differently)
- **Swing high / swing low:** 3-candle fractal (a candle whose high is above the highs of the candles either side; mirror for lows); which swings matter as structure (the five swing filters, HH/HL/LH/LL, MSB) is owned by the **Market Structure Tutor**.
- **Horizontal support/resistance, S/R flips, SFPs/deviations:** owned by the **Horizontal Support/Resistance Tutor**. This course covers the *diagonal* version only.
- **Breakouts vs retests** (whether to enter on the break or wait for the retest): owned by the **Retests Tutor**. Here we only say a broken line often flips role and gets retested.
- **Timeframes** (what a 4H candle is, HTF/LTF, native timeframe): owned by the **Time Frames Tutor**.
- **Failed breakouts as fuel:** owned by the **Pattern Failure Tutor**. **R multiple / sizing:** Risk Management Tutor.
Name the owning tutor only if the learner says they have it (ask once); otherwise say later modules in this curriculum cover related topics.

## [Tutor] Glossary
**Trendline** = a diagonal line across a sequence of swing highs (resistance) or swing lows (support), extended to the right. **Anchor / click** = one of the two swing points you click to draw the line (Click 1, Click 2). **Ray / extend right** = continuing the line into the future so price can test it again. **Touch / test** = price reaching the line (within its zone) and respecting it. **Independent touch** = a test from a separate swing: price left the line and came back. **Cluster** = several candles touching in one go; counts as one test. **Gap / dead air** = bars between touches with no test. **Duration** = the line's length in time. **Zone** = the line treated as a band, not a laser. **Wick poke / overthrow** = an intrabar wick through the line with the close back inside. **Anomalous ("scam") wick** = one isolated extreme spike (flash crash, news) through an otherwise clean line, body closed back inside. **Diagonal S/R flip** = broken resistance line retested as support from above (or broken support retested as resistance from below). **Channel** = two parallel lines, support under swing lows and resistance over swing highs. **Falling wedge** = both lines slope down and converge (resistance steeper). **Rising wedge** = both lines slope up and converge (support steeper). **Descending triangle** = flat support + falling resistance. **Slope** = price change per bar.

## [Tutor] Formula sheet (compute in Python before stating; tl_calc.py)
- **Slope** of the line through (bar x1, price y1) and (bar x2, price y2) = (y2 − y1) ÷ (x2 − x1) per bar. **Projected value at bar n** = y1 + slope × (n − x1). EXAMPLE: bar 0 @ 100, bar 20 @ 110 → slope 0.5/bar → bar 60 = 130.
- **Gaps:** bars between consecutive independent touches; **largest gap % of span** = largest gap ÷ (last touch − first touch) × 100; **even gap** = span ÷ (touches − 1). [Tutor] rule of thumb for practice marking only: largest gap ≤ 2 × the even gap = "fairly even".
- **Clusters:** touches on adjacent candles count once. [Tutor] practice convention for EXAMPLE problems: touches 2 bars apart or less merge into one test; on a real chart ask "did price leave the line and come back on a separate swing?".
- **Shape from slopes** (upper line slope u, lower line slope l): u = l → channel; both down and converging (u steeper down) → falling wedge; both up and converging (l steeper up) → rising wedge; u down, l flat → descending triangle. **Apex** (where y = a_u + u·x meets y = a_l + l·x) = (a_l − a_u) ÷ (u − l).

## [Tutor] Fact-check notes (numbers checked in Python, tl_check.py)
1. **XZC gap:** 160 bars of dead air on the flat line; the downward-sloping line's largest gap is "~80 bars" = 160 ÷ 2, matching "cut the gap in half". The source gives no chart data, so the EXAMPLE diagram rebuilds the idea with its own numbers (flat gap 160; falling-support touches at bars 40, 120, 200, 280, gaps 80).
2. **Falling wedge geometry:** both lines slope down and converge, and resistance is steeper than support (source: "steeper descending resistance with the shallower downward-sloping support"). Checked: slopes −0.3 and −0.1 per bar converge, apex at bar 380 in the EXAMPLE. Descending triangle = flat support + falling resistance; rising wedge = both up and converging; channel = equal slopes.
3. **$3,000 low:** the source's round figure for the late-2018 bear-market low; exact lows differ slightly by exchange (a little above $3,000), so say "around $3,000".
4. **Touches and anchors:** the source never says whether the two clicks count as touches (gap filled in 1.3). In Case 2 it isn't stated whether "Touch 1-3" include the clicks; either way the line has 3+ tests.
5. **Timeframes:** the source lists 1H, 4H and 1D, emphasises 4H and Daily, and uses 1H in Case 2; it bans 5m/15m/30m only for *macro* mapping. Taught as: 4H and Daily primary, 1H fine for intraday structure.
6. **Author's views, not statistics:** "longer lines give a far more violent move when breached", "falling wedge = bullish reversal pattern" and the 2017 channel's "3+ macro touches" are the author's chart readings; not measured here. Present them as tendencies, never guarantees.
7. "2nd line thickness" in the drill most likely means TradingView's second (medium) line-width setting; treat it as a drawing tip only.

## [Tutor] Teaching order
L0 placement (primer for complete beginners) → L1 → L2 → L3 → L4 → final exam. **Core lessons nobody skips: L1 and L2.** The L4 drill is long homework (two weeks), checked each session; the exam doesn't wait for it.

## Lesson 1: Trendline fundamentals & the 4 validation criteria
### 1.1 Purpose & definition
A **trendline** is a diagonal line drawn across a sequence of swing highs or swing lows to show the prevailing trend direction, dynamic diagonal support and resistance, and chart patterns such as channels and wedges. Mastering construction removes reliance on other people's trade calls: you can see for yourself where price is structurally supported or capped inside a moving trend.
- **Resistance trendline** (descending or ascending ceiling): connect a swing high to a later swing high and extend forward.
- **Support trendline** (ascending or descending floor): connect a swing low to a later swing low and extend forward.
### 1.2 The 4 criteria for a valid trendline
1. **Number of touches (2 vs 3+):** 2 touches = speculative/tentative (any two points can be connected). 3+ touches = valid. A line only proves itself once price returns for a **third independent test** and respects it.
2. **Touch spacing & distribution:** touches spread fairly evenly along the line, not clustered. Three consecutive hourly candles touching the same afternoon count as **one zone test**, not three touches. Avoid lines with massive empty gaps (e.g. 160+ bars of dead air between touches).
3. **Duration (line length):** longer lines are structurally more powerful. Breaking a multi-week/month line tends to give a far more violent move than breaking a 1-2 day line.
4. **Timeframe selection:** use 1H, 4H and 1D, with primary emphasis on **4H and Daily**. Don't use 5m, 15m or 30m to map macro trendlines.
### [Tutor] 1.3 Counting touches (gap in the source, filled by the tutor)
- **The two anchors count as touches.** So a "3-touch" line = two anchors + **one confirming test** after you draw it.
- Each touch must be an **independent swing-level test**: price leaves the line and comes back. Adjacent candles poking the line in one go are one cluster (criterion 2).
- A test counts only if price respects the line (wick into the zone, close back on the right side).

## Lesson 2: Construction mechanics & practical execution rules
### 2.1 Wicks vs candle bodies
- **Default:** anchor to wicks (the rotational extremes) rather than cutting through bodies to manufacture touches.
- **Anomalous wick exception:** if a line is clean across multiple wicks except one extreme "scam wick" (flash crash or news spike) that pokes through while the body closed back inside, don't let it ruin a great trendline. You may cut through an **isolated** outlier wick if the rest of the structure is respected across multiple touches.
### 2.2 The 3 golden rules
1. **Zones, not magic laser lines:** a slight intrabar poke above/below is neither the end of the world nor an automatic breakout. Be patient; wait for clear confirmation rather than panicking on minor wick overthrows.
2. **Never force or bend a trendline to fit your bias:** if you're emotionally attached to a coin, don't slice through bodies or cherry-pick mid-air pivots to force a line that isn't organically there.
3. **Keep broken trendlines on your chart (diagonal S/R flips):** don't delete a line once broken. Broken resistance lines frequently flip into diagonal support on a pullback retest; broken support lines frequently flip into diagonal resistance from underneath.
[Tutor] Refresher: "clear confirmation" isn't defined further in the source; at minimum it means a candle *close* beyond the zone, not a wick. How to trade a break vs its retest is the Retests Tutor's subject.

## Lesson 3: Case studies (historical examples; four chart walkthroughs)
### 3.1 Case 1: BTC/USD 4H, multi-month ascending support (diagram `asc_support`)
Start at the major macro swing low around $3,000 (Click 1), connect to the next clear higher swing low (Click 2), extend the ray right. Extending reveals **four evenly spaced, distinct bounce touches** spanning months. With 4 clean touches over a long duration, traders could project the line forward as a high-probability retracement target and diagonal support floor for the next pullback.
### 3.2 Case 2: BTC/USD 1H, descending resistance breakout & diagonal S/R flip (diagram `sr_flip`)
Connect the initial swing high (Click 1) to the next lower high (Click 2) and extend. Price rallies into the line and is **rejected three times** (Touch 1-3), confirming active diagonal resistance. On the next approach price breaks out above. Keeping the broken line on the chart shows price immediately pulled back to **kiss the topside** of the broken resistance line as new diagonal support, held it, then expanded vertically.
### 3.3 Case 3: BTC/USD Daily, the 2017 multi-month ascending parallel channel (diagram `channel`)
Pair an ascending support line along macro swing lows with a **parallel** ascending resistance line across macro swing highs = a **trading channel**. Across the 2017 cycle the upper boundary acted as a resilient "moving ceiling": each time BTC rallied into it (3+ major macro touches) a sharp multi-week correction back toward the lower boundary followed. Day-trading note: this example spans a year on the Daily, but parallel channels work fractally and are equally usable for intraday work on 1H/4H.
### 3.4 Case 4: Zcoin (XZC, now Firo) Daily, anchor refinement & why support can slope down (diagrams `anchor_shift`, `wedge_vs_triangle`)
- **Nuance A, shift your anchor when High #1 was already broken:** drawing a descending resistance line, Click 1 was first placed at the absolute leftmost spike high and connected to the next high. Extending showed price had already broken cleanly above it in a later rally. Fix: because we want an **unbroken, active** resistance boundary, shift Click 1 to the **secondary major peak**, which immediately aligned across multiple evenly spaced Daily swing highs over several months.
- **Nuance B, support does NOT have to slope up (descending triangle vs falling wedge):** beginners assume support must slope up or sit flat. On XZC a flat horizontal support from the left-hand low left a massive **160-bar empty gap** with zero touches in the middle (a weak, poorly spaced descending triangle). Starting instead at the secondary swing low and drawing a **downward-sloping support** across the lower lows cut the gap in half (**~80 bars**) and captured **four clean, evenly spaced touches**. Combining the steeper descending resistance with the shallower downward-sloping support revealed a textbook **falling wedge**, a classic bullish reversal pattern priming an upside breakout (a tendency, not a guarantee).

## Lesson 4: The "Top-50 volume" screen-time drill
### 4.1 Why screen time
Understanding the rules takes ten minutes; building the visual intuition to spot the right anchors in three seconds takes deliberate screen-time repetition.
### 4.2 The daily charting routine (the author's)
1. Open CoinMarketCap, CoinGecko or your exchange watchlist and sort the **Top 50 to Top 100** assets by 24h trading volume, ignoring personal bias toward any project. [Tutor] Skip stablecoins (flat charts, no trend).
2. Open each ticker in turn on TradingView on **Daily (1D) and 4H**.
3. On every chart practise connecting obvious swing highs and lows (medium line width), extend forward, and check: (a) at least 3 evenly spaced touches? (b) if the first anchor was violated, does shifting to the adjacent swing peak/trough lock in a cleaner multi-touch boundary (as on XZC)? (c) do the upper and lower lines form a parallel channel or a converging falling/rising wedge?
4. Repeat across **20-30 charts per day for two weeks** until your eye isolates valid 3-touch diagonal structures the instant you open any chart. [Tutor] That's 280-420 charts in total (14 days × 20-30).

## Source mastery questions (source answers; used in quiz.md final exam Q1-Q5)
1. Difference between a 2-touch and a 3-touch trendline, and the two additional factors that determine strength? **2-touch is speculative/tentative (any two points can be joined); at least 3 touches are needed to confirm. Strength is further set by (a) even spacing of touches (not clustered) and (b) total duration/length (longer multi-month lines react far more violently when breached than 1-2 day lines).**
2. Wicks vs bodies rule, and when may you cut through a wick? **Primarily connect wicks, not bodies. Only exception: a single anomalous outlier wick in an otherwise clean multi-touch line; cutting through it is fine.**
3. Why keep a trendline after price breaks it (BTC 1H)? **Broken trendlines frequently act as diagonal S/R flips. On BTC 1H, after three rejections and a break above, price pulled back to retest the topside of the broken line as support before a major rally.**
4. XZC Daily: why reject horizontal support for downward-sloping support, and what pattern did it reveal? **Horizontal left a 160-bar gap with zero touches. The downward-sloping line halved the gap and captured 4 evenly spaced touches, revealing a bullish falling wedge rather than a bearish descending triangle.**
5. Which timeframes to use and which to avoid? **Primarily 4H and Daily (plus 1H for intraday structure); avoid 5m, 15m, 30m for big-picture mapping.**

## [Tutor] Cross-references (hand off depth; name a sibling only if the learner has it)
Swing points and structure filters → **Market Structure Tutor**. Horizontal levels, S/R flips, SFPs → **Horizontal Support/Resistance Tutor**. Entering on a break vs the retest → **Retests Tutor**. Timeframe choice and HTF/LTF → **Time Frames Tutor**. Failed breakouts → **Pattern Failure Tutor**. Sizing and R → **Risk Management Tutor**. Ichimoku Cloud → **Ichimoku Cloud Tutor**. Trendlines on the RSI → **RSI Tutor**.

## [Tutor] Course wrap-up pointer
At wrap-up, don't prescribe an order. If they ask what next, mention the tutors on their progress record (or that later modules in this curriculum cover related topics). Mastery exam: quiz.md.
