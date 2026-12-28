# Horizontal Support/Resistance course content
Source: "Horizontal Support & Resistance Mastery & The Clean Double Close (CDC) Execution Playbook", based on CryptoCred's Technical Analysis Series lectures on horizontal support/resistance and the CDC trade setup (referred to below as "the author"). The Thrust Candle Stop is credited to Trader Dante. Course text below follows the source faithfully. **[Tutor]** marks teaching aids added for this tutor (diagram, notes, worked numbers, glossary), not source content.
**[Tutor] Shared definitions (from sibling tutors, not redefined here).** Swing high/low = 3-candle fractal; trend, HH/HL/LH/LL and breaks of structure as Market Structure Tutor teaches them. Candle closes → Candlestick Charts Tutor; timeframe alignment → Time Frames Tutor. Stops, sizing and R-multiples beyond the R:R-to-FTA arithmetic here → Risk Management Tutor. This course uses those terms at the level the source does.

**[Tutor] Historical case studies.** Every named price in this course (BTC $19k–$20k and $30k, ETH $1,200 and $2,700, BTC $45k LFG/Luna bull trap, LINK, MATIC, BNB, EUR/USD, USD/CHF, GBP/USD, USD/CAD charts) is a past chart used to illustrate a concept. Always say "in this historical example"; never present them as current, live or upcoming levels. For today's price, use the playbook's Live data rule.
**[Tutor] Sibling topics.** Stop clusters, liquidity and order flow (1.2 mechanism 4, Rule 4, Spikes, Enhancer 3) are taught here only at the level the course states; deeper detail → Market Microstructure Tutor. Position sizing and R-multiples beyond the R:R arithmetic below → Risk Management Tutor. Engulfing and other candle patterns → Candlestick Charts Tutor. Trend definition, swing structure, BOS → Market Structure Tutor. (Playbook Handoffs.)
**[Tutor] Fact-check notes.** "Overlap 90% of the time" (2.1) and "rally 40%" (Rule 2) are the author's illustrative figures, not measured statistics; say so if asked. Everything else is conceptual. All tutor numbers below were computed in Python.

# Lesson 1: The Epistemology of Technical Analysis & Why Levels Work
1.1 The Spectrum of "Does Technical Analysis Work?"
Asking "Does Technical Analysis work?" without defining the scope of the claim leads to false binaries. Belief in TA exists across a wide spectrum:
* The Hard Determinism Extreme (Flawed): The belief that price charts contain 100% of all public and private information—including upcoming news shocks and unreleased catalysts—allowing a trader to predict future price moves with near-certainty.
* The Weak Probabilistic Premise (Institutional Reality): The observation that market price action is not completely random, and certain prices appear "stickier" and more structurally important than others in a replicable, modellable way. You do not need TA to predict the future to make money; you only need certain price zones to offer non-random reactions where you can structure asymmetric risk-to-reward bets.
1.2 The Five Microstructure Mechanisms Behind Horizontal Levels
Why do horizontal lines drawn from historical price action continue to cause reactions weeks or months later? Five documented market mechanics explain the phenomenon:
1. The Self-Fulfilling Prophecy: In heavily retail- and technically-driven markets, thousands of participants look at the exact same charts, timeframes, and obvious swing points, creating overlapping order flow and positioning at identical levels.
2. Order Herding: Market participants naturally cluster their resting limit orders around salient historical reference points and round numbers (just like herding sheep).
3. Order Splitting & Breakeven Unwinding:
   * Unfilled Institutional Splits: When a large participant initiates an outsized move from a price zone, fractions of their split limit orders often remain unfilled at the origin level; when price returns, those resting orders defend the level.
   * Underwater Breakeven Exits: Traders who bought a support level right before it broke down are trapped underwater. If they refused to puke at the lows, the first return of price back to that broken support level is their breakeven point—causing them to dump their longs to "get out flat," which naturally creates selling pressure and turns old support into new resistance.
4. Stop Market Order Clustering: Both protective stop-losses and momentum breakout triggers cluster tightly above Swing Highs and below Swing Lows, creating predictable, one-sided liquidity cascades when swept.
5. Crypto Reflexivity (Price <-> Fundamentals Flywheel): In cryptocurrency markets, protocol fundamentals are heavily dictated by token price. When price rises, Total Value Locked (TVL), developer grants, user attention, and fundamental metrics improve—which in turn drives price higher in a reflexive loop (and vice versa on the way down).
1.3 The Golden Rule: "Mapping a Market Is Not Trading It"
One of the biggest traps for developing traders is spending all day drawing pristine horizontal lines on TradingView and mistaking charting for trading.
* Drawing a level only accomplishes Trade Identification—telling you where you might want to do business.
* A horizontal line on a chart tells you nothing about your entry trigger, invalidation point, position sizing, trade management, or asset selection. Two traders can have the exact same horizontal level on their screen and take completely opposite trades with vastly different outcomes. Your edge lies in the execution system built around the level, not the line itself.

# Lesson 2: Defining & Identifying High-Probability Levels
2.1 Cutting Through the "Naked Trading" Jargon
Retail trading education is notorious for taking the exact same concept and rebranding it under dozens of proprietary buzzwords: Support/Resistance Levels, Ranges, Clusters, Supply & Demand Zones, Order Blocks, Pivots, Quasimodos (QMs).
Do not be intimidated by the vocabulary. If you put a Range Trader, a Supply/Demand Trader, and an ICT/Order Block Trader in front of the same blank chart, their levels will overlap 90% of the time because they are all visually isolating the exact same historical inflection points.
2.2 The Canonical Definition & The 5 Structural Building Blocks
Definition of a Level: A specific price—or tight cluster of prices—that has either acted as a floor (support) or ceiling (resistance) in the past, or preceded a large impulsive move. Colloquially, it is an area on the chart where price action is visibly non-random and "the market clearly gives a shit about what happens there".
Every meaningful horizontal level on a chart is derived from one of five structural building blocks:
| Building Block Archetype | Visual Structure on the Chart | Market Meaning & Function | Historical Case Study (illustrative, not current levels) |
| 1. Peak of a Rally | Price rallies sharply, hits a ceiling, and reverses downward. | Marks raw Resistance (supply ceiling where buyers were overwhelmed). | LINK/USD (Chainlink): Major rally peaks at a standout horizontal ceiling that repeatedly rejects subsequent rallies. |
| 2. Bottom of a Dump | Price sells off sharply, hits a floor, and stages a meaningful bounce. | Marks raw Support (demand floor where sellers were absorbed). | BTC/USD ($19k–$20k): Sharp dump from $30k bottoms out at $19k–$20k, establishing the multi-month macro Range Low. |
| 3. Consolidation Between Impulses ("The Sandwich") | Impulsive Move -> Tight Sideways Consolidation -> Second Impulsive Continuation. | Marks a pivotal Continuation / Re-Accumulation Node that acts as support/resistance when price eventually pulls back. | MATIC/USD (Polygon): Massive vertical rally pauses for a 1-month tight consolidation ("middle of the sandwich") before blasting to new highs; the consolidation later holds as major macro support on the pullback. |
| 4. Consolidation Preceding an Impulse (Base/Origin) | A tight range or base from which price violently explodes to break market structure. | Marks the Origin of Imbalance (Supply/Demand Zone) where aggressive institutional positioning began. | Tracing a structural breakout candle straight back to the final consolidation base before the expansion. |
| 5. Recurring Pivot / Flip Zone | A highly price-sensitive horizontal axis tested repeatedly from both above and below. | Classic S/R Flip Axis acting alternately as a ceiling (resistance) and floor (support). | ETH/USD ($1,200 Level): Acted as multi-month Range High resistance -> broke out -> held as macro support on the retest -> broke down and churned as a central pivot. |
2.3 The 3-Question Heuristic for Finding Levels on Any Blank Chart
If you open a blank chart and feel lost, ask three simple visual questions to anchor your levels immediately:
1. "Where did a big move START?" (Trace outsized displacement candles back to their origin base).
2. "Where did a big move PAUSE before continuing?" (Mark the consolidation "sandwich" mid-trend).
3. "Where did a big move STOP and reverse?" (Mark major range highs and lows).
2.4 Top-Down Hierarchy & The "Obviousness" Filter
* Top-Down Mapping: Start on the Monthly (1M) and Weekly (1W) timeframes and work down to the Daily (1D) and Intraday (4H/1H). Areas where a Monthly, Weekly, and Daily level overlap create high-probability Multi-Timeframe Confluence Zones.
* Avoid the "Lines Every $10" Trap: Beginners clutter their charts with horizontal lines every $10 with zero empty space. If every price is marked as important, no price is important. Having only 3 to 4 standout macro zones on a chart is ideal—it eliminates decision fatigue and forces you to sit on your hands while price is in "no man's land".
* The Visual Eye Test: There is a strong positive correlation between the visual obviousness of a level and its reliability. If you have to squint, zoom in, and tilt your monitor to convince yourself a level exists, delete it—good levels jump off the screen immediately.
2.5 Supplementary Levels: Time-Based Opens & Round Numbers
Never trade these two categories blindly in isolation, but use them as high-value Confluence Enhancers when they align with structural horizontal levels:
1. Time-Based Opens (Daily, Weekly, Monthly Open):
   * Help you visualize real-time higher-timeframe candle construction (Wick vs. Body phase).
   * Bearish Daily Bias Walkthrough: Suppose yesterday printed a bearish engulfing candle at Daily resistance, giving you a bearish bias for today. Early in the session, price rallies above the Daily Open, hits an intraday resistance level, and gets smacked back below the Daily Open. Mentally, you can visualize that the rally above the Daily Open just formed the Upper Wick of today's Daily candle, and dropping back below the Daily Open initiates the Bearish Real Body expansion phase downward.
2. Psychological Round Numbers ($1.00, $1,000, $20,000, $30,000):
   * Especially useful during parabolic trend price discovery (where no historical left-hand chart structure exists) or major macro panics. Traders naturally cluster take-profit orders, front-run entries, and set stops around clean round numbers.

# Lesson 3: The 7 Operational Rules & Nuances of Level Trading
Rule 1: The Polarity Flip Principle (Broken Support = Resistance)
When a valid support level breaks decisively, your default expectation is that it will flip into Resistance on a future retest; when resistance breaks, you expect it to flip into Support.
Rule 2: Judge a Level by Its Native Timeframe
Higher-timeframe (HTF) structures produce larger moves, but they also require proportionally more time to unfold.
* The Low-Timeframe Impatience Error: Beginners mark a Weekly support level, switch to a 1-hour chart, watch price touch the level for 60 minutes without "mooning immediately," declare the level broken, and abandon the thesis—only for the Weekly level to bottom out over the next two weekly candles and rally 40%.
* The Candle-Count Equivalence: Waiting for two 1-hour candles to form at a 1-hour level is identical to waiting for two Weekly candles (two full weeks) to form at a Weekly level. Always evaluate a level's holding power on the timeframe from which it was drawn.
Rule 3: The First / Fresh Test Is the Best Test (Same-Side Touch Decay)
When trading bounces off a structure, the first ("fresh") test carries the highest statistical probability.
* Conversely, repeated back-to-back tests of a level from the same direction make the level progressively weaker, not stronger.
* Why? Every time price hammers down into a horizontal support floor and produces a weaker, shallower bounce (printing lower highs into the floor), resting limit buy orders are being progressively consumed/depleted. If a support level were genuinely strong, price would bounce violently away and stay away—not hover on top of it hammering the door 6 times in a row. Never buy the 5th or 6th consecutive test of a support floor.
Rule 4: Anatomy of a True Breakout vs. Stalling Trap
The best breakouts move rapidly away from the broken level and offer little to no time for an easy retest.
* When a major resistance level breaks, covered short stops (Buy Stops) + fresh momentum breakout buyers should create a massive one-sided liquidity imbalance, forcing price to expand vertically to find passive sellers.
* Red Flag: If price breaks through a major level and immediately stalls or chops sideways right on top of the level, it means passive limit sellers are easily absorbing the breakout buyers—dramatically increasing the odds of a failed breakout trap.
* Retest Timing Rule: If a true breakout retests immediately, the dip should be wicked up instantly on lower timeframes. Otherwise, healthy retests occur only after price has expanded far away from the level and returns after significant time and space.
Rule 5: Reclaimed Levels Restore Their Original Polarity
What happens when a Support-to-Resistance flip fails?
* Suppose Support breaks downward. You expect it to act as Resistance on the way back up.
* Instead, price blasts straight back up and closes above (reclaims) the broken support level.
* The Polarity Switch: The instant a broken level is reclaimed and accepted back inside its original territory, its original function is restored. Broken support that gets reclaimed upwards must immediately be treated as Support again; broken resistance that fails and drops back inside the range must immediately be treated as Resistance again.
Rule 6: Trend Alignment & Trap Asymmetry
Trend context dictates which levels you expect to hold and which breakouts you expect to fail:
| Market Regime | Expectation for Support | Expectation for Resistance | Breakout vs. Breakdown Reliability |
| Uptrend (Bullish) | Expect Support to HOLD | Expect Resistance to BREAK | Upside breakouts tend to stick; downside breakdowns are highly likely to be Bear Traps / Deviations. |
| Downtrend (Bearish) | Expect Support to BREAK | Expect Resistance to HOLD | Downside breakdowns tend to stick; upside breakouts are highly likely to be Bull Traps / Deviations. |
Rule 7: Wicks vs. Candle Bodies — How to Draw Zones
Should you draw horizontal levels from candlestick Wicks or Real Bodies?
* Use Wicks (Extreme High/Low): When hunting for Spike / SFP / Stop-Run setups, because stop-loss orders cluster just beyond the absolute wick extreme.
* Use Candle Bodies (Open/Close): When isolating the core structural reversal zone or S/R flip, as marking bodies narrows the zone and allows tighter limit order placement. (In the CDC setup of Lesson 5, the author specifically anchors single-swing levels to the lowest candle close before a rally for support, and the highest candle close before a drop for resistance).
* Beginner Solution: Box out the entire turning-point candle (from the candle body edge to the wick tip) as a rectangular zone rather than agonizing over a single thin line.

# Lesson 4: The 5 Core Setup Archetypes at Horizontal Levels
Before diving into the specialized CDC setup in Lesson 5, every trade taken at a horizontal level falls into one of five core setup archetypes:
1. "Same-Way" Level Trades (Range Continuation):
   * Premise: Support is support until broken; resistance is resistance until broken.
   * Execution: Fading the edges of a range-bound market (buying Support at BTC $19k; shorting Resistance at LINK Range High) on the assumption that the boundary will hold.
2. Breakout / Breakdown Trades (Balance -> Imbalance):
   * Premise: A major multi-touch level has finally given way, signaling a transition from equilibrium (balance) into directional expansion (imbalance).
   * Chart Examples: Shorting the macro breakdown of BTC $30,000 support or ETH $2,700 support for massive downside trend continuation.
3. Support / Resistance Flips (Polarity Retests):
   * Premise: Waiting for a level to break first, then entering on the first pullback retest as old support flips to new resistance (or old resistance flips to new support).
   * Chart Example: BNB/USD breaking below macro range support, spending weeks below it, and rallying back to retest the exact broken support floor as new ceiling resistance.
4. Deviations / Failed Breakouts:
   * Premise: "Breakouts should be bullish; when a bullish pattern fails, it is deeply bearish. Breakdowns should be bearish; when a bearish pattern fails, it is deeply bullish." When price breaks outside a range, fails to find acceptance, and closes back inside the range, it traps breakout traders and targets the opposite side of the range.
   * Chart Example: BTC $45,000 LFG (Luna Foundation Guard) Bull Trap: Bitcoin broke above major $45k triple-top resistance on heavy news buying, failed to hold, and closed back below $45k—marking the macro cycle bull trap before a massive collapse.
5. Spikes (Swing Failure Patterns / Liquidity Sweeps):
   * Premise: Price briefly wicks through a key Swing High or Swing Low to trigger clustered stop-market orders and breakout chasers, gets absorbed by passive limit orders, and closes back inside the level within a single candle. Works fractally across all timeframes in crypto from the 5-minute chart up to the Weekly.

# Lesson 5: The "Clean Double Close" (CDC) Setup — Complete Mechanical Playbook
5.1 Origin & Core Logic: Profiting When an S/R Flip Fails
Whether a trader calls a setup an Over-and-Under, Quasimodo (QM), Range Reclaim, or Deviation, the underlying engine is identical: Support/Resistance Flip Failure.
The author developed the Clean Double Close (CDC) setup by auditing his losing trades in his trading journal. He noticed two recurring phenomena:
1. He would mark a clean support level, watch a candle close below it, delete the level thinking it was "washed," and then watch price blast back above the level and rally massively without him.
2. Whenever he tried to trade a standard S/R Flip (e.g., buying a retest of broken resistance) and got stopped out as price smashed back below the level, the ensuing move in the opposite direction was violently explosive because all the S/R flip traders and breakout buyers were simultaneously trapped underwater.
5.2 Exact Structural Rules of the Clean Double Close (CDC)
Level Delineation Rule for CDC:
Unless you are using an obvious multi-touch horizontal boundary, anchor your horizontal line to the Candle Body Close:
* For Support: Draw the horizontal line at the lowest candle close before a meaningful rally.
* For Resistance: Draw the horizontal line at the highest candle close before a meaningful drop.
Bullish CDC Rules (Failed Breakdown / Reclaimed Support):
1. Establish Support: A clear horizontal support level is established on the chart.
2. Break 1 (The False Breakdown): Price closes cleanly below the support level (leading the market to believe support is broken and should flip to resistance).
3. The "No Interaction" Rule (CRITICAL): While price is trading below the broken support level, there must be ZERO retest touches or wick rejections against the underside of the level. If price comes up, taps the underside of the broken support as resistance, fumbles around, and then breaks higher, the CDC setup is INVALIDATED.
4. Break 2 (The Impulsive Reclaim): The very next time price interacts with the level, it closes cleanly and impulsively back ABOVE the support level.
5. Directional Forecast: Trapped breakdown shorts and S/R flip sellers are now squeezed underwater; anticipate continuation to higher prices upon a retest of the reclaimed level from above.
Bearish CDC Rules (Failed Breakout / Reclaimed Resistance):
1. Establish Resistance: A clear horizontal resistance level is established.
2. Break 1 (The False Breakout): Price closes cleanly above the resistance level.
3. The "No Interaction" Rule: While above the level, price must not dip down to test and bounce off the level as support.
4. Break 2 (The Impulsive Breakdown): The next time price reaches the level, it closes cleanly and impulsively back BELOW the resistance level.
5. Directional Forecast: Breakout buyers are trapped at the highs; anticipate continuation to lower prices.
5.3 The Two Variants: "Immediate" vs. "Rounded" CDC
Both variants obey the exact same rules (Clean Close Out -> Zero Retest Interaction -> Impulsive Close Back Inside), differing only in the time and space between Break 1 and Break 2:
(Source sketch summary: IMMEDIATE BEARISH CDC — 2-candle back-to-back trap: Break 1 closes above resistance, Break 2 on the very next candle closes back below, then retest & drop. ROUNDED BEARISH CDC — time & space between breaks, no touch in the middle; Break 2 on next return smashes straight back below, then retest & drop.)
**[Tutor] Diagram** (clean recreation of the source sketch; R = resistance line at the highest close before a drop; B1 = Break 1 close, B2 = Break 2 close):
```
 IMMEDIATE BEARISH CDC                    ROUNDED BEARISH CDC
 (B2 is the very next candle)             (time & space, zero touches of R)

         B1                                     ______
        /\                                  B1 /      \
 R ----/--\---------/\---- R          R ----/----------\------/\---- R
      /    \B2      /  \                   /            \B2   /  \
            \      /    \ drop                           \   /    \ drop
             \____/ retest                                \_/ retest
                     from below                               from below
```
Both: **close outside** (B1) → **zero interaction** with R while outside → **impulsive close back inside** (B2) → retest of R from the other side → continuation. A Bullish CDC is the mirror image at support. Draw `cdc_variants` (playbook Diagrams) for a proper picture.

| Feature | Variant A: Immediate CDC | Variant B: Rounded CDC |
| Candle Timing | Break 2 occurs on the very next candle immediately following Break 1 (e.g., Day 1 closes above resistance; Day 2 immediately closes back below resistance). | Time and space elapse between Break 1 and Break 2 (price trades away from the level for several candles without retesting it, then smashes straight back through on its first return). |
| Psychological Mechanism | Pure False Breakout / Rejection Trap—buyers could not even hold price above resistance for a single subsequent candle. | Pure S/R Flip Failure—traders waiting to buy the first pullback to broken resistance get completely run over as price slices straight through it. |
| Historical Chart Walkthroughs (case studies) | ETH/USD (Daily): Closes above resistance on Day 1; immediately closes back below on Day 2; retests level on Day 3 and dumps. USD/CHF ("Swissy" Daily): Both a Bullish Immediate CDC at the lows and a Bearish Immediate CDC at the range high. | EUR/USD (Daily): Smashes above old high resistance, trades higher for several days without touching the level, then smashes straight back below on a giant bearish candle, retests the underside, and dumps. GBP/USD ("Cable"): Rounded excursion above prior highs followed by a clean close back below. |
5.4 Optimal Timeframes for the CDC Setup
* Primary Sweet Spot: Daily (1D) and 4-Hour (4H) charts. A Daily CDC shows where intraday traders have been systematically trapped across a 24-hour cycle, generating massive unwinding fuel.
* Intraday Viability: Can be traded on the 1-Hour (1H) and 15-Minute (15m) charts only if anchored to a major higher-timeframe level, though lower timeframes carry significantly more candle-close noise.
5.5 Mechanical Execution: The 3 Entry Triggers & 2 Stop-Loss Models
A. The 3 Entry Trigger Options
Once Break 2 (the impulsive reclaim candle) officially closes back across the level, you have three ways to enter the trade:
1. Entry Option 1: Market Order on the Break 2 Candle Close
   * How It Works: The instant the second candle closes back across the level, you fire a Market Order to enter immediately.
   * Pros: Guarantees you never miss the move when price runs away without a pullback (as seen on the second Swissy bullish example where price rocketed straight up after Break 2 without retesting the line).
   * Cons (The R:R Trap): If the Break 2 candle is massive and closes far away from the horizontal level—and close to the First Trouble Area (FTA) target—entering at the close destroys your Reward-to-Risk ratio. (In the USD/CAD intraday walkthrough, the reclaim candle closed so high up near opposing resistance that buying the close only offered ~1.3R, rendering a market-on-close entry unactionable).
2. Entry Option 2: Resting Limit Order at the Reclaimed Level (the author's primary method)
   * How It Works: As soon as the Break 2 candle closes, place a resting Limit Buy (for Bullish CDC) or Limit Sell (for Bearish CDC) directly on the horizontal level itself to catch the post-reclaim wick retest.
   * Pros: Completely mechanical, zero emotional discretion, maximizes Reward-to-Risk ratio, and allows you to calculate exact position sizing and R-multiples in advance.
   * Cons: Price may expand immediately without pulling back to tap your limit order, resulting in an unexecuted missed trade (which is a normal, zero-cost part of trading).
   * Chart Examples: Worked to the tick on the EUR/USD Rounded Bearish CDC, the ETH/USD Immediate Bearish CDC, and the USD/CHF Highs Bearish CDC.
3. Entry Option 3: Discretionary Market Order on Level Retest Reaction
   * How It Works: Wait for price to pull back to the reclaimed level, watch lower-timeframe price action for confirmation that the level is holding, and enter manually via market order. Harder to backtest systematically.
B. The 2 Stop-Loss Placement Models
Where is a CDC trade invalidated?
1. Stop Option 1: The Thrust Candle Stop (Trader Dante Method — Aggressive)
   * Rule: Place your stop-loss just beyond the high/low of the specific candle that caused Break 2 (the impulsive reclaim candle).
     * Bullish CDC: Stop goes just below the low of the bullish candle that closed back above support.
     * Bearish CDC: Stop goes just above the high of the bearish candle that closed back below resistance.
   * When to Use: Ideal when Break 2 is a large, commanding engulfing candle whose extreme also represents the furthest point of the trap (as seen on the EUR/USD and first Swissy low examples).
   * Danger / Exception: If the Break 2 candle is small or started right near the level, placing a stop at its high/low puts your stop right inside the horizontal S/R zone or leaves a prior candle's wick exposed right next to it. (On the Swissy Bearish Highs walkthrough, two daily highs were clustered tightly together; using the lower candle high got spiked out by a retest of the previous day's high—proving you should step your stop above the slightly higher adjacent candle).
2. Stop Option 2: The Furthermost Deviation Stop (Structural — Conservative)
   * Rule: Place your stop-loss beyond the absolute lowest low (for Bullish CDC) or absolute highest high (for Bearish CDC) formed during the entire excursion outside the level between Break 1 and Break 2.
   * When to Use: Essential when the Break 2 thrust candle stop would land directly inside a neighbouring Support/Resistance zone (demonstrated via the Blank-Chart Stop Eye Test on the second EUR example where a Thrust Candle stop landed smack inside an upper resistance cluster).
   * Drawback: On wide Rounded CDC setups where price traveled a long way outside the level before returning, the Furthermost Deviation stop may be so wide that it ruins the Reward-to-Risk ratio.
5.6 The 4 Probability Enhancers (A+ Setup Checklist)
Before pulling the trigger on any CDC setup, grade it against four probability enhancers:
1. Superior Level Selection (Mandatory Prerequisite): The horizontal level must be a clean, violent, obvious Higher-Timeframe inflection point (multi-touch boundary, major Range High/Low, or sharp single-swing origin). Never force a CDC on random mid-range noise.
2. Violent, Fast Break 2 Displacement (Mandatory Prerequisite): The second candle that reclaims the level must be fast, large, and impulsive (ideally an engulfing candle). A sluggish candle that barely closes $2 back across the line with a huge counter-wick shows weak buyer/seller commitment and fails to trap participants.
3. Break 1 Spikes Into an External Liquidity Pool (High-Value Confluence): The setup's win rate surges when Break 1 doesn't just close outside the candle-body level, but its wick simultaneously sweeps an obvious adjacent Swing High or Swing Low stop cluster (demonstrated on the Swissy low and high charts where Break 1 swept resting swing-point stops before Break 2 reversed).
4. Macro Trend Alignment (Induced Counter-Trend Liquidity):
   * In a Macro Uptrend: Only hunt for Bullish CDCs (Bear Traps). Uptrends use brief breaks below support to induce late retail shorts and shake out weak longs, providing the fuel to blast to new highs.
   * In a Macro Downtrend: Only hunt for Bearish CDCs (Bull Traps). Downtrends use brief breaks above resistance to induce FOMO breakout longs so institutional sellers can fill their shorts at premium prices.


# Practical exercises
Practical Exercise 1: Top-Down Level Mapping & The "3-Zone" Constraint
1. Open a clean chart of BTC/USD or ETH/USD and delete all drawings.
2. Starting on the Weekly (1W) and Daily (1D) charts, apply the 3-Question Heuristic (Where did a big move start? Where did it pause? Where did it stop and reverse?).
3. Force yourself to narrow the entire chart down to no more than 4 major horizontal zones where multiple timeframes overlap. Label each zone by its structural archetype (Peak of Rally, Bottom of Dump, Post-Impulse Consolidation Sandwich, or S/R Flip Axis).
Practical Exercise 2: Backtesting 20 Historical "Clean Double Close" (CDC) Setups
Scroll back through 2 years of Daily (1D) or 4-Hour (4H) price history on a major FX pair (EUR/USD, USD/CHF, GBP/USD) or crypto pair (BTC/USD, ETH/USD) and document 10 Immediate CDCs and 10 Rounded CDCs:
* Anchor your horizontal lines strictly to the highest candle close before a drop (for resistance) or lowest candle close before a rally (for support).
* Verify that zero wick retest interaction occurred between Break 1 and Break 2.
* Log whether Entry Option 2 (Limit Order at the Reclaimed Level) got filled on the subsequent candle(s), which stop method (Thrust Candle vs. Furthermost Deviation) was required to pass the Blank-Chart Stop Eye Test, and the resulting R-multiple to the First Trouble Area (FTA).

**[Tutor] Marking and set-up:** Exercise 1 after Lesson 2 (or after Lesson 3 for complete beginners); Exercise 2 is long-running homework set after Lesson 5 (marking guidance in quiz.md). The learner works on their own charting platform; they describe or screenshot charts. Never ask for exchange logins.

# [Tutor] Worked CDC numbers (EXAMPLE prices, computed in Python; R:R = reward to FTA ÷ risk to stop)
**W1, Immediate Bullish CDC.** Support 100.00. Break 1 candle: low 97.40, close 98.20. Break 2 (next candle): low 97.90, close 104.00. First Trouble Area (FTA) 112.00.
- Entry 1 (market on B2 close 104.00), thrust stop 97.80: 8.00 / 6.20 = **1.29R** (the R:R trap: B2 closed far from the level).
- Entry 2 (limit at 100.00), thrust stop 97.80: 12.00 / 2.20 = **5.45R**.
- Entry 2, furthermost deviation stop 97.30 (below B1's 97.40 low): 12.00 / 2.70 = **4.44R**.
**W2, Rounded Bearish CDC.** Resistance 50.00. Excursion above for 9 candles, highest high 56.00, no touch of 50.00. Break 2 candle: high 51.20, close 48.50. FTA 44.00.
- Entry 2 (limit 50.00), thrust stop 51.30: 6.00 / 1.30 = **4.62R**.
- Entry 2, furthermost deviation stop 56.10: 6.00 / 6.10 = **0.98R** → the Rounded-CDC wide-stop problem (5.5 drawback).
- Entry 1 (market on close 48.50), thrust stop 51.30: 4.50 / 2.80 = **1.61R**.
Before choosing either stop, run the Blank-Chart Stop Eye Test: does the stop sit inside another S/R zone or just inside an adjacent candle's wick?

# [Tutor] Key ideas at a glance
- Level = price/tight cluster that acted as floor/ceiling or preceded an impulse. 5 blocks: Peak of Rally, Bottom of Dump, Sandwich, Base/Origin, Flip Zone.
- 3 questions: where did a big move START, PAUSE, STOP and reverse? 3–4 standout zones per chart.
- Rules: 1 flip; 2 native timeframe (candle-count equivalence); 3 fresh test best, repeated tests weaken; 4 true breakouts run, stalls trap; 5 reclaimed levels restore polarity; 6 trend asymmetry; 7 wicks for spikes/SFPs, bodies for zones/CDC.
- Setups: Same-Way, Breakout/Breakdown, S/R Flip, Deviation, Spike.
- CDC: level at extreme close → B1 close outside → zero interaction → impulsive B2 close back inside → retest. Immediate = B2 next candle; Rounded = time & space. Entries: close / limit at level (primary) / discretionary retest. Stops: thrust candle (aggressive) / furthermost deviation (conservative). Enhancers: superior level and violent B2 (mandatory), B1 sweeps liquidity, macro trend alignment.
- R:R = |target − entry| / |entry − stop|, target = FTA.

# [Tutor] Glossary (define the first time used, in plain words)
Support: a floor where buying stopped a fall. Resistance: a ceiling where selling stopped a rise. Level/zone: a price or tight band that mattered before. Polarity flip: broken support becomes resistance (and vice versa). Timeframe (1M, 1W, 1D, 4H, 1H, 15m): how much time one candle covers. Candle body: open-to-close part; wick: the thin extremes. Close: last price of a candle. Impulse/displacement: a fast, large move. Consolidation: sideways chop. Range High/Low: top/bottom of a sideways range. Swing High/Low: a local peak/trough. Limit order: rests at a chosen price. Market order: fills now at the best price. Stop-loss: order that exits a losing trade. Stop cluster / liquidity pool: many stop orders resting beyond an obvious swing point. Breakout/breakdown: price leaves a range up/down. Deviation / failed breakout / trap: price leaves, fails, closes back inside. SFP (Swing Failure Pattern) / spike: a single-candle wick through a swing point that closes back inside. Bull trap / bear trap: failed breakout up / failed breakdown down. CDC: Clean Double Close. Break 1 / Break 2: the close outside / the close back inside. FTA (First Trouble Area): the first opposing level in the trade's path, used as target. R:R (reward-to-risk): reward ÷ risk; R-multiple: result in units of risk. Confluence: several reasons at the same price. Daily/Weekly/Monthly Open: that candle's opening price. TVL: total value locked in a crypto protocol. Reflexivity: price and fundamentals feeding each other.

# [Tutor] Order of teaching
L0 placement → L1 (1.1, 1.2, 1.3) → L2 (2.1–2.5) → Exercise 1 → L3 (Rules 1–7) → L4 (5 archetypes) → L5 (5.1–5.6, W1/W2) → Exercise 2 set as homework → final exam. Core lessons nobody skips: 2, 3, 5.
