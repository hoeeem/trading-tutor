# Entry Triggers course content
Source: "Entry Triggers, Execution Mechanics & The 6 Archetypes for Putting on Risk", based on CryptoCred's video "Technical Analysis Series - Entry Triggers (UPDATED)" (referred to below as "Cred"). Course text follows the source faithfully; video timestamps are omitted. **[Tutor]** marks teaching aids added for this tutor, not source content. Every number in [Tutor] notes is checked in Python (if missing, recompute in Python before stating).

**[Tutor] Historical case studies.** Every chart walkthrough is a past chart used to illustrate a concept, never a current level: SOL $135.64 (2021–22), ETH $4,740 range high (late 2021), ETH $1,390/$1,400/$1,200/$1,900 (2022), ETH $200–$300 and $420–$470 Weekly clusters (2018–2020), BTC $19.8k–$20k (2022), BTC $65k–$69k all-time-high deviation (Nov 2021), BTC ~$45k Terra/LFG triple-top deviation (Mar–Apr 2022; Terra/LUNA and the Luna Foundation Guard collapsed in May 2022, so treat it purely as history), BNB $210 and MATIC $0.34–$0.38 (summer 2022 liquidation flush), AVAX Weekly ranges, S&P 500 Monthly cluster and $3,630–$3,680 range low (2022). Dates are approximate. Always say "in this historical example". MATIC has since been rebranded POL. For today's prices use the playbook Live data rule; never invent a price.

**[Tutor] Shared definitions (from sibling tutors; not redefined here).** Swing high/low = 3-candle fractal; HH/HL/LH/LL and market structure breaks (and the structure filters) as Market Structure Tutor teaches them. Horizontal levels, S/R flips, range highs/lows, deviations/SFPs as Horizontal Support/Resistance Tutor teaches them. Rounded vs immediate retests as Retests Tutor teaches them. Native/adjacent timeframes as Time Frames Tutor teaches them; HTF→LTF zooming as Top-Down Approach Tutor teaches it. Maker/taker, limit vs market orders, liquidations and trapped participants in depth → Market Microstructure Tutor. Stops, position sizing, R-multiples in depth → Risk Management Tutor. Candle patterns (engulfing etc.) → Candlestick Charts Tutor. This course uses those terms at the level the source does.

**[Tutor] Teaching order.** L1 §1.1→1.4; L2 law first, then the table row by row; L3 §3.1→3.3; L4 §4.1→4.3; L5 §5.1→5.2; then Exercise 1 and Exercise 2 (homework), then the final exam (quiz.md). The source's six exam questions are inside the final exam.

# Lesson 1: Trading Plans, Disorganisation vs. Psychology & Defining Entry Triggers
## 1.1 Anatomy of a Complete Trading Plan
A Trading Plan dictates the objective rules under which you engage with the market, treating trading as a business rather than waking up and buying whatever is green on a mobile app. Every complete trading plan must answer five sequential questions:
1. The Setup (Expectation): What do I want to see on the chart that confers an edge?
2. The Entry Location & Trigger: Where do I want to get in (price), and HOW do I get in when the setup forms?
3. Invalidation (Stop-Loss): Where is my thesis proven wrong?
4. Target (Take-Profit): Where do I get out in profit?
5. Position Sizing: How much capital am I betting on this idea?
## 1.2 Why "Bad Trading Psychology" Is Usually Just Disorganisation
Traders constantly pull limit orders at the last second, FOMO-chase green candles in the middle of nowhere, or act erratically, and then blame their "terrible trading psychology"—buying stacks of trading psychology books to fix it.
* Cred's Diagnostic Insight: The vast majority of execution failures perceived as "psychological flaws" are not psychological at all—they are the direct symptom of procedural disorganisation (not having a written, unambiguous rule for how you enter and exit). Once you implement strict organisational rules for entry triggers, emotional self-sabotage largely disappears.
## 1.3 What Is an Entry Trigger? (Bridging the "Social Media Squiggle" Gap)
Definition of an Entry Trigger: The specific set of conditions under which a trade idea materialises into an active position—the exact mechanism by which you put on risk and transition from a market observer into a market participant.
* The "Crypto Twitter Squiggle" Illusion: On social media, analysts draw a horizontal support box and plot a squiggly arrow bouncing off the box and going to the moon (\__/-->). While that looks like a plan, it completely glosses over what actually happens inside the box: Do you place a resting limit order at the top of the box? Do you ladder across it? Do you wait for a candle close? Do you market-buy after a wick? Your P&L is determined by your execution, not your arrows.
## 1.4 The 5 Criteria of a Valid Entry Trigger
To build a replicable system, your entry trigger must satisfy five criteria:
1. Clearly Identifiable: Unambiguous enough to spot in real time.
2. Consistent & Replicable: Occurs frequently enough to execute repeatedly.
3. Easy to Track & Journal: Quantifiable so you can review and optimise performance.
4. Proximate to the Trade Idea: Must execute reasonably close to the actual structural level where your thesis lives (if you want to buy a $20k support level, your entry trigger shouldn't fire at $23k).
5. Non-Emotionally Driven: Governed by objective chart mechanics rather than fear or greed.

# Lesson 2: Master Overview — The 6 Entry Trigger Archetypes
Before breaking down each trigger's mechanics and live chart examples, review the complete 6-trigger taxonomy and the overarching Confirmation vs. Price Sliding Scale:
The Fundamental Law of Entry Triggers: "There is no free lunch in markets. The more confirmation you demand, the worse entry price you get; the less confirmation you demand, the better entry price you get."
Entry Trigger | Order Type Used | Where & When Execution Happens | Best Market Context
1. Outright Price | Resting Limit Order (Maker) | Directly ON the pre-determined S/R level the instant price touches it. | First Test / Best Test of fresh, obvious HTF levels, especially Rounded Retests with lots of time & space.
2. Wick Price | Limit and/or Market Orders | BEYOND the level (buying below support at a discount; selling above resistance at a premium). | Fast, outsized, liquidation-driven moves into "do-or-die" HTF levels where wicks/overthrows are expected.
3. Deviation | Limit and/or Market Orders | 2-Stage Process: After price (1) shoots past structure (excess) AND (2) closes/falls back within structure. | Range-bound markets and multi-touch levels that have already been traded before.
4. Break in Structure (BOS) | Limit and/or Market Orders | After price reaches an HTF level and prints LTF Market Structure confirmation (HH+HL at support; LH+LL at resistance). | Experienced traders only; when unsure of level quality (e.g., an "okay-ish" level or 50/50 range midpoint with no bias).
5. Candle Close | Market Order (primarily) | Immediately upon a native-timeframe Candle Close rejecting or breaking the level. | Reducing LTF noise in HTF swing trading (Weekly/Daily) and clear macro momentum breakouts.
6. Low-Timeframe Fractal | Market and/or Limit Orders | Zooming into a wide HTF Zone (5%–20% wide) on an LTF chart and waiting for a complete LTF setup to form inside it. | Narrowing down wide HTF Supply/Demand or consolidation boxes to get tight invalidation for a macro swing.

# Lesson 3: Deep-Dive into Triggers 1, 2 & 3 (Level-Proximate & Trap Triggers)
## 3.1 Entry Trigger 1: Outright Price (Resting Limit Orders at the Level)
* Mechanism: You identify a support or resistance price, place a resting Limit Buy or Limit Sell order directly at that coordinate in advance, and let the market fill you if price trades there.
* Live Chart Walkthroughs from Lecture:
  1. SOL/USD ($135.64 Bearish S/R Flip): Solana broke below $135.64 support and rallied back months later for a rounded underside retest. Leaving a resting limit sell at $135.64 filled near the exact top before a macro collapse.
  2. ETH/USD ($4,740 Range High Reclaim / Underside Retest): After ETH deviated above its range high and fell back inside, leaving a resting limit sell at the $4,740 range boundary filled cleanly on the rounded retest.
  3. S&P 500 (Monthly Untested Breakout Cluster): Leaving a resting limit buy at the Monthly breakout cluster caught the exact macro bottom bounce.
* Pros:
  * Fill Price Control & Maker Fee Savings: As a liquidity maker, you control your exact fill price and pay significantly lower fees (or earn rebates), which compounds massively over hundreds of trades.
  * Enforces Discipline & Eliminates Last-Second Fear: When price dumps aggressively toward a support level (like ETH dropping toward $1,390), traders watching live often panic, convince themselves "It looks too scary, it's going lower!", and cancel their limit order at the last second—only to watch price wick slightly below their canceled order and moon without them. Resting limits protect you from last-second emotional self-sabotage.
* Cons:
  * No-Fills & Partial Fills: Price may front-run your limit by a few ticks or barely tap it without filling your full size.
  * Misses Deeper Wick Discounts & Deviations: Because 100% of your size fills right at the outer line, you cannot capture the extra discount if price wicks deeper through the level.
  * Less Obvious Invalidation: Unlike a deviation or SFP (which gives you an obvious wick extreme for your stop), placing a blind limit order on a level before price arrives requires estimating your stop distance using left-hand chart structure.
  * The 50/50 Discretion Trade-Off: You are already filled before you can see how price reacts to the level. However, for most beginners, this is actually a Pro because zooming into a 5-minute chart as price touches an Hourly level usually causes traders to over-analyze micro-chop and FUD themselves out of winning trades.

## 3.2 Entry Trigger 2: Wick Price (Buying the Discount Below Support / Selling the Premium Above Resistance)
* Mechanism: Recognising that markets rarely turn to the exact tick—especially on Daily and Weekly charts—you intentionally place your orders below support (at a discount) or above resistance (at a premium) to catch the wick portion of the candle.
  * First-Principles Logic: "If I believe the market will reverse and go up from $1.00, and the market gives me a chance to buy it at $0.99, why not buy it at $0.99?"
* Live Chart Walkthroughs from Lecture:
  1. BTC/USD ($19k–$20k Prior Cycle High Support): None of the Daily tests of the $19.8k–20k level were tick-perfect; scooping wicks roughly 4% below the candle-body level yielded vastly superior entries.
  2. BNB/USD ($210 Weekly Range Low): During the summer liquidation flush, bidding the wick below the $210 Weekly floor captured up to a 12% discount relative to the horizontal line on the exact same trade thesis.
  3. MATIC/USD ($0.34–$0.38 Weekly Cluster): Fishing for the wick below the $0.34 lower boundary captured an extra 10%–20% discount before the macro rally.
* Pros:
  * Superior Entry Price, Tighter Stop & Larger Size: Buying near the tip of the wick puts you closer to invalidation, keeps you "above water" almost the entire trade (avoiding the psychological drain of hovering in red P&L), and gives you a Bailout Cushion—if the support bounce is weak and turns into a bearish retest of the broken level from underneath, your discounted wick entry is actually in profit at the level, letting you exit for a small gain or breakeven instead of a full stop-out.
* Cons & The "Scaling Bandwidth" Rule:
  * The Runaway Averaging Trap: If you think $1,390 is resistance and price blasts to $1,500, telling yourself "Awesome, I'm catching an even bigger wick!" while averaging into a losing position means you are no longer trading a wick—your thesis is simply wrong and you are fighting a real breakout.
  * Missing Clean Bounces: If you get too greedy placing bids far below support and price bounces cleanly off the actual line, you get zero fill on a winning idea.
  * Timeframe Bandwidth Scaling Rule: Scale your wick allowance strictly to the timeframe and volatility: allow 5% to 15% only on violent, liquidation-driven Weekly/Daily flushes into major macro levels, versus just 0.5% to 2% on normal Intraday (1H/4H) structures.

## 3.3 Entry Trigger 3: Deviation (Failed Breakout / Two-Step Reclaim)
* Mechanism: A strict two-ingredient trigger:
  1. Ingredient 1 (Excess): Price pushes past the boundaries of a support or resistance structure.
  2. Ingredient 2 (Re-Acceptance Inside): Price fails to hold outside and closes/falls back within the original boundary. (Crucial Rule: While price is still trading above resistance, you do NOT know if it is a deviation yet—it is only confirmed as a deviation once it falls back inside the structure).
* Live Chart Walkthroughs from Lecture:
  1. BTC/USD ($65k–$69k All-Time High Weekly Deviation): Bitcoin broke above its spring all-time high, failed to hold, and closed the Weekly candle back inside the range—wiping out open interest and confirming a macro deviation.
  2. BTC/USD ($45k Terra/LFG Triple-Top Deviation): Broke above triple-top resistance on Luna Foundation Guard buying, then closed back inside the range on the Daily/Weekly chart.
  3. ETH/USD ($4,000+ Range High & $3,000 Pivot Deviations): Two clean examples of price shooting past horizontal structure and closing back below to trigger major sell-offs.
* Pros:
  * Built-In, Unambiguous Invalidation: Nine times out of ten, your hard stop-loss is automatically defined by the highest high of the failed breakout (or lowest low of the failed breakdown), because genuine structures rarely "double deviate".
  * Trapped Participant Fuel (Microstructure Edge): Every breakout buyer who bought the excess above resistance is now trapped underwater once price falls back inside the range. As savvy shorts step in and trapped longs puke their positions at breakeven or a loss, selling pressure compounds rapidly.
* Cons & Cred's Execution Rule (Market vs. Limit on Deviations):
  * Missing Direct Bounces: Sometimes support just holds and resistance just rejects on the first touch without ever deviating.
  * The Order-Type Dilemma After Confirmation: Once price closes back inside the range to confirm the deviation, how do you actually enter?
    * If you place a Limit Order back at the reclaimed level, price might consolidate briefly and take off without ever pulling back to fill you (as happened on the S&P 500 $3,630–$3,680 range-low deviation, where waiting for a limit retest missed the entire rally).
    * If you fire a Market Order immediately on the reclaim close, price might pull back to retest the level first, forcing you to sit through temporary drawdown and giving up extra R:R.
  * Cred's Personal Rule for Deviation Execution:
    1. Aggressive Engulfing Reclaim -> Market Order: If the candle that falls back inside the range is a violent, fast engulfing candle, enter full size via Market Order on the close.
    2. Slow / Rounded Deviation -> Limit Order at the Level: If price deviated, spent significant time drifting, and then broke back inside with time and space, leave a resting Limit Order at the broken level to catch the rounded retest.

# Lesson 4: Deep-Dive into Triggers 4, 5 & 6 (Confirmation, Candle Close & Fractal Triggers)
## 4.1 Entry Trigger 4: Break in Structure (LTF Momentum Confirmation at an HTF Level)
* Mechanism: You consider an HTF level too questionable to place a blind limit order on, so when price arrives at the level (e.g., Daily resistance at $1,460), you drop down to an intraday chart (1H/15m/5m) and wait for price to print a Lower-Timeframe Market Structure Break (LH + LL at resistance, or HH + HL at support) to prove the level is holding before entering.
* Why This Is Cred's LEAST Favourite Trigger:
  * The Pros: It saves you when a news catalyst or volatility spike blitzes straight through your level without stopping (where a resting limit order gets run over).
  * The Cons:
    1. Terrible Signal-to-Noise Ratio: Because a Weekly level can take two full weeks to resolve, staring at a 1-minute or 5-minute chart inside a Weekly zone exposes you to endless fakeouts and chop.
    2. Turns Into Momentum Chasing & Detached Entries: By the time lower timeframes print clear LH + LL momentum breakdown candles away from resistance, a third to half of the entire move is already over, detaching your entry price far from the level and ruining your R:R.
    3. Locks You Out of Swift V-Reactions: Many of the best fresh levels tap the price and violently reject in 1–2 candles without ever building a neat lower-timeframe market structure pattern—leaving confirmation hunters behind on the best "sitters".
* When to Use It: Reserve strictly for experienced traders dealing with a mediocre/uncertain level (e.g., a 50/50 range midpoint where you have zero directional bias and need extra proof before risking capital).

## 4.2 Entry Trigger 5: Native Candle Close
* Mechanism: Waiting for a candlestick on the exact same native timeframe as the structure (e.g., a Daily close at a Daily level, or a Weekly close at a Weekly level) to close in the expected direction—either rejecting the level or breaking through it—and executing via Market Order on the close.
* Cred's "Close to the Level" Filter (Crucial Nuance):
  * When trading a Candle Close bounce or rejection, you want the confirming candle to close relatively close to the structural level itself.
  * Why? If a Weekly or Daily candle rejects resistance with a massive wick and closes 25%–50% away from the level, chasing that close is dangerous because subsequent candles frequently retrace to "fill in" a large portion of that extended wick back toward the level before the real move continues—allowing patient traders to get a much better limit entry. Conversely, when multiple candles reject a level and close tightly near it (without running away), entering on the close keeps your stop tight and your R:R intact.
* Live Chart Walkthroughs from Lecture:
  1. S&P 500 ($3,630–$3,680 Range Low): Daily close back above the deviated range low triggered an immediate impulse with near-zero drawdown.
  2. ETH/USD ($1,900 Weekly Merge Top & $1,400 Prior Cycle High): On the Weekly chart, ETH closed cleanly below $1,900 resistance; at $1,400 support, multiple scary wicks all closed right on top of the $1,400 level, offering tight risk-defined close entries.
  3. ETH/USD ($1,200 Daily Resistance Shelf): A resting limit order at $1,200 after the breakout got no fill, whereas buying the first Daily close above $1,200 suffered only 1 day of minor chop before catching the entire rally.
  4. BNB/USD (Weekly Range Low & High) & AVAX/USD (Weekly Range High Reclaim & Range Low Breakdown): Demonstrated how Weekly closes close to the boundary on BNB and Weekly breakout/breakdown closes on AVAX strip out weeks of intraday noise.

## 4.3 Entry Trigger 6: Low-Timeframe Fractal (Narrowing Down a Wide HTF Zone)
* Mechanism (The Trader Mayne / TraderSZ / Exo Playbook):
  1. You identify a Higher-Timeframe Area of Interest on the Monthly or Weekly chart—such as a pre-breakout consolidation cluster on ETH between $200 and $300 or $420 and $470.
  2. The Wide-Box Problem: When you measure that Weekly consolidation box, it is 10% to 20% wide. Nobody wants to blindly "spray and pray" limit orders across a 20% range or eat a 15% drawdown from the bottom of the box to the top.
  3. The Fractal Solution: Wait patiently for price to enter that 20% Weekly box. Then, drop down a proportional number of timeframes to your Execution Timeframe and wait for a complete, self-contained Low-Timeframe Setup (e.g., an LTF Deviation, SFP, or Head-and-Shoulders/Right-Shoulder breakdown) to form anywhere inside the Weekly box.
  4. Execute based on the LTF setup's entry and tight LTF invalidation, while holding the position for Weekly Swing Targets.
  (Diagram in source: a 20% wide weekly resistance box; an LTF deviation/SFP forms inside the box, stop just above the LTF spike high, Entry Trigger 6 fires on the LTF breakdown, target next Weekly support.)
* The Timeframe Proportionality Rule (Critical Guardrail): To avoid drowning in noise when using Entry Trigger 6, maintain strict proportionality between your HTF Zone and your LTF Execution chart—never jump across too many timeframes:
  * Monthly Zone -> Hunt for setups on the Weekly / Daily chart (NOT the 5-minute chart!).
  * Weekly Zone -> Hunt for setups on the Daily / 3-Day / 12-Hour chart (NOT the 1-minute chart!).
  * 4-Hour Zone -> Hunt for setups on the 1-Hour / 15-Minute chart (NOT a tick chart!).

# Lesson 5: Combining Entry Triggers, Sequential Re-Entries & Beginner Guidelines
## 5.1 Entry Triggers Are Not Mutually Exclusive (Mixing & Pivoting)
You are never locked into using only one entry trigger per level—they can be combined simultaneously or chained sequentially when a first attempt stops out:
1. Combining Triggers Simultaneously (Deviation + Limit Split):
  * Once a Deviation (Trigger 3) confirms via a candle close back inside support, you can enter 50% of your position immediately via a Candle Close Market Order (Trigger 5) and place the remaining 50% as a Resting Limit Order (Trigger 1) at the reclaimed support line—sharing the exact same invalidation low.
2. Sequential Pivoting After a Stop-Out (Trigger 1 -> Trigger 3):
  * Suppose you place an Outright Price Limit Order (Trigger 1) at support, and price slices straight through your level and stops you out.
  * Instead of tilting or deleting the level, watch what happens next: if price fails to find acceptance below the level and closes back above it, your failed Trigger 1 trade has just morphed into a textbook Deviation Setup (Trigger 3)! You can immediately re-enter via Market Order on the reclaim (or Limit Order on the retest) on the exact same structural thesis.
## 5.2 Prescription for Developing Traders & Eliminating "Confirmation Cowardice"
* Where Beginners Should Start: Do not start with Trigger 4 (Break in Structure) or complex multi-timeframe fractals on 5-minute charts, as you lack the screen time to filter intraday chop. Start with the two most objective, trackable triggers: Trigger 1 (Outright Price Limit Orders at fresh HTF levels) and Trigger 5 (Native Timeframe Candle Closes).
* Never Use "Waiting for Confirmation" as an Excuse for Cowardice: Many traders hide behind "waiting for confirmation" because they are terrified of taking a loss. Remember that the market pays you a return solely for bearing uncertainty and putting on risk.

# Practical Assignments & Mastery Assessment
Practical Exercise 1: The 6-Trigger Historical Chart Scavenger Hunt
Open TradingView on BTC/USD, ETH/USD, or SOL/USD and find, label, and screenshot one historical example of each of the 6 Entry Triggers:
1. Trigger 1 (Outright Price): A fresh, multi-month Rounded Retest of a Daily/Weekly level where a blind limit order on the line worked cleanly.
2. Trigger 2 (Wick Price): A liquidation flush into a Weekly support zone where bidding 4%–10% below the candle-body line captured the wick discount.
3. Trigger 3 (Deviation): A 2-step excess and reclaim at a Range High or Range Low, marking the exact candle that confirmed the deviation and the automatic stop level at the extreme.
4. Trigger 4 (Break in Structure): An HTF resistance touch where the 1-Hour chart printed LH + LL inside the level.
5. Trigger 5 (Candle Close): A Weekly or Daily rejection where the confirming candle closed tightly near the level rather than 30% away.
6. Trigger 6 (LTF Fractal): A wide (10%+) Weekly consolidation box narrowed down using a Daily or 4-Hour setup inside the box.
Practical Exercise 2: Auditing Your Last 20 Trades by Entry Trigger Type
Add an Entry Trigger Used (1–6) column to your Trading Journal for your last 20 trades (and next 20 live trades):
* Calculate your Fill Rate, Win Rate, and Average Realised R-Multiple for each trigger type.
* Identify whether you are leaving expectancy on the table by waiting for too much confirmation (Trigger 4) or getting run over by placing blind limits on non-fresh levels (Trigger 1).

# Source Mastery Exam (Knowledge Check)
1. According to Cred, why do most traders pull their limit orders at the last second or chase trades in no man's land, and why do trading psychology books usually fail to fix it?
 Answer: Because most issues perceived as "bad trading psychology" actually stem from disorganisation and the lack of a clear, written Trading Plan / Entry Trigger rule set. When price dumps aggressively toward a level, a trader without predefined mechanical rules for how they transition from observer to participant will default to emotional panic; fixing your procedural organisation fixes the psychology.
2. What are the two mandatory ingredients required to confirm Entry Trigger 3 (Deviation), and how does Cred decide whether to execute a confirmed Deviation using a Market Order versus a Limit Order?
 Answer: The two mandatory ingredients are (1) Excess (price moving past the boundaries of the support/resistance structure) and (2) Re-acceptance (price closing or falling back within the original boundary). Once confirmed, if the reclaim candle is a fast, aggressive engulfing move, Cred executes full size via Market Order on the close; if the deviation was slow and rounded over time and space, he places a resting Limit Order at the reclaimed level to catch the retest.
3. When using Entry Trigger 2 (Wick Price), what is the "Bailout Cushion" trade management advantage if your bounce thesis turns out to be wrong, and what is the greatest danger of taking Wick Price entries too far?
 Answer: The Bailout Cushion: If you buy the wick 5%–10% below a support level and the support level actually breaks and turns into resistance on an underside retest, price rallying back up to retest the broken level from underneath puts your discounted wick entry in profit—allowing you to scratch the trade for breakeven or a small profit when you realize support failed. The Greatest Danger: Failing to scale your wick bandwidth to the timeframe and continuing to average into a runaway breakout far past the level (e.g., shorting at $1,500 and calling it a "wick" on a $1,390 resistance level) when your thesis is already invalidated.
4. Why is Entry Trigger 4 (Break in Structure) Cred's least favourite trigger, and what is the "Confirmation vs. Price Sliding Scale"?
 Answer: Waiting for LTF market structure confirmation at an HTF level has a low signal-to-noise ratio (causing overtrading in chop), locks you out of fast V-reversals ("sitters" that bounce immediately in 1–2 candles), and forces you to chase momentum after 30%–50% of the move has already played out. This reflects the Confirmation vs. Price Sliding Scale: the more confirmation you demand, the worse entry price you get; the less confirmation you demand, the better entry price you get.
5. When using Entry Trigger 5 (Candle Close) on a Weekly or Daily chart, why does Cred prefer the confirming candle to close close to the horizontal level rather than far away from it?
 Answer: Because if a Weekly or Daily candle leaves a giant wick and closes very far away from the level, subsequent candles frequently retrace backward to "fill in" a large portion of that wick closer to the original level before continuing—meaning chasing an extended candle close gives you a terrible entry price and poor R:R compared to entering when closes happen tightly near structure.
6. How does Entry Trigger 6 (Low-Timeframe Fractal) solve the problem of a 15%–20% wide Weekly resistance consolidation box, and what is the "Timeframe Proportionality Rule"?
 Answer: Instead of blindly laddering limit orders across an entire 20% wide Weekly box (which creates massive drawdown and wide stops), you wait for price to enter the Weekly box, drop to a lower timeframe, and wait for a self-contained LTF setup (like an LTF deviation or SFP) to form inside the box—giving you a precise entry and tight LTF invalidation while targeting Weekly levels. The Timeframe Proportionality Rule states your execution timeframe must stay reasonably close to the setup timeframe: pair a Monthly zone with the Weekly chart, a Weekly zone with the Daily/12H chart, and a 4-Hour zone with the 1H/15m chart—never jumping from a Weekly box to a 1-minute chart.

# [Tutor] Fact-check notes (verified in Python, ett_check.py; historical prices from Binance Weekly candles, May–Aug 2022)
Flags are teaching notes; the source's claims are kept as written above.
- F1 **Wick %, BTC.** Wick discount = (level − entry) ÷ level. The June 2022 flush went to about $17,622 (Binance): 11.9% below $20,000 (11.0% below $19,800). So "roughly 4% below" fits the typical Daily tests, not the deepest wick.
- F2 **Wick %, BNB.** Low about $183.4 vs $210 = 12.7% below. That matches "up to 12%" (roughly).
- F3 **Wick %, MATIC.** Low about $0.316: 7.1% below the $0.34 lower boundary, 16.8% below $0.38. A 10–20% discount below $0.34 would mean fills at $0.306–$0.272, which that flush did not reach on Binance. So the "10%–20%" only works if you measure from the top of the cluster, or from another feed or period. Say so if a learner checks it.
- F4 **Zone width.** The table says 5%–20%, §4.3 says 10%–20% and Exercise 1 says 10%+. But the ETH $200–$300 cluster is 50% wide measured from $200. The $420–$470 cluster is 11.9% wide (from $420) or 10.6% (from $470), which does fit. Teach "wide = roughly 5–20%+; the exact figure is the author's rule of thumb".
- F5 **"15% drawdown" in a 20% box.** Box 100–120: going from the bottom to the top is a 20% move (or 16.7% measured from the top). If you ladder evenly (100, 105, 110, 115, 120), your average is 110 and the worst point is 9.1% against you. So "15%" is the author's round figure, not exact maths.
- F6 **Runaway example.** $1,390 → $1,500 is 7.9% above the level. That falls inside the 5–15% Weekly/Daily allowance from the bandwidth rule. The example is a trap because price is running away in a breakout, not taking a liquidation wick, and on a 1H/4H level 7.9% is far beyond 0.5–2%. Teach it as "the bandwidth must be set in advance for the level's timeframe, and you never keep averaging once price goes beyond it". (In §3.1 the source calls ETH $1,390 support; in §3.2 it is used as resistance in a hypothetical. These are separate illustrations.)
- F7 **Weekly zone → which LTF?** §4.3 says Weekly zone → Daily/3-Day/12-Hour. Exercise 1 says a "Daily or 4-Hour setup", and exam Q6 says "Daily/12H". Teach the §4.3 list. Accept 4H in Exercise 1 as the source allows it, but note it is one step further than the rule's list.
- F8 **BTC 4% vs bandwidth.** About 4% below a Daily level falls between the two bands (0.5–2% intraday, 5–15% HTF flush). The bands are guidance, not hard edges.
- F9 **BOS lateness.** "A third to half of the move" (§4.1) and "30%–50%" (exam Q4) agree roughly (1/3 ≈ 33%).
- F10 **Stops (consistent).** Trigger 3's stop is the extreme of the failed breakout or breakdown (§3.3, Exercise 1). The §5.1 split shares "the exact same invalidation low", which is the deviation's low, so these agree. In the §5.1 pivot (T1 stopped out → reclaim), the new stop is the low of the failed breakdown. Trigger 5's ETH $1,200 example is a breakout close (no fill on the limit, then buying the Daily close). The "close to the level" filter applies to bounce/rejection closes. Both hold.
- F11 **Author estimates, not statistics:** "nine times out of ten", "rarely double deviate", "a third to half", the bandwidth %s, "vast majority" of psychology issues.

# [Tutor] Formula sheet (EXAMPLE numbers, all in ett_check.py)
- Wick discount (long) = (level − entry) ÷ level × 100. Premium (short) = (entry − level) ÷ level × 100. Example: $1.00 level, $0.99 fill → 1.0%.
- R multiple (long) = (target − entry) ÷ (entry − stop). Short: (entry − target) ÷ (stop − entry). Realised R = profit or loss ÷ initial risk.
- Wick vs outright: support 100, stop 90, target 130 → 3.0R at 100 vs 7.0R at 95. If you risk the same amount, the 95 entry allows 2× the size ((100−90) ÷ (95−90)).
- Bailout cushion: buy 93 under support 100. Support breaks and price retests 100 from below → +7.53% at the level.
- §5.1 split: support 100, deviation low 94 (stop), reclaim close 103, target 115 → 1.33R at 103, 2.5R at 100, average 101.5 → 1.8R if both fill. If the limit never fills: half size at 1.33R.
- Deviation short: resistance 100, excess high 106 (stop), close back 98, target 85 → 1.62R market vs 2.5R limit at 100.
- BOS lateness: resistance 1,460, stop 1,500, target 1,300 → 4.0R at the level. After a third of the move (1,406.67) → 1.14R.
- Candle close far away: resistance 100, close 75, stop 103, target 50 → 0.89R. A close at 95 → 5.62R.
- LTF fractal: Weekly box 100–120 (short). An LTF spike high 112 and entry 109, target 90 → 6.33R. Versus a blind short at 100 with a stop above the box at 121 → 0.48R.
- Audit: fill rate = filled ÷ planned. Win rate = winners ÷ filled. Average R = sum of realised R ÷ filled. Example (8 planned): T1 0.67 / 0.5 / 0.5R; T5 1.0 / 0.67 / 1.17R; T4 1.0 / 0.5 / −0.1R.

# [Tutor] Glossary
Entry trigger: the exact rule that turns an idea into a position. Limit order (maker): rests at a price you choose and adds liquidity. Market order (taker): fills now at the best available price. Fill rate: how many of your planned entries actually filled. Partial fill: only part of your size filled. Front-run: price turns a few ticks before your order. Wick: the part of a candle beyond its body. Discount/premium: buying below support or selling above resistance. Deviation: price goes past a level (excess) and then closes back inside it (re-acceptance). SFP (swing failure pattern): a deviation of a swing high or low. Reclaim: closing back across a level. BOS: break in structure (HH+HL or LH+LL as Market Structure Tutor defines them). Native timeframe: the timeframe the level was drawn on. HTF/LTF: higher/lower timeframe. Execution timeframe: the chart where you take the entry. Invalidation: the price where your idea is proven wrong (your stop). R: one unit of initial risk. Sitter: a fresh level that reacts instantly. Confirmation cowardice: using "waiting for confirmation" to dodge risk.

# [Tutor] Refreshers
- L1: plan = Setup → Entry location & trigger → Invalidation → Target → Size. A drawn squiggle is a setup, not an entry trigger.
- L2: more confirmation = worse price; less confirmation = better price. There is no free lunch.
- L3: T1 fills at the line. T2 goes beyond the line, within a bandwidth fixed in advance. T3 = excess + close back inside, with the stop at the extreme.
- L4: T4 = LTF HH+HL / LH+LL at an HTF level (late; experienced traders, mediocre levels). T5 = native-TF close, entered only if it closed near the level. T6 = LTF setup inside a wide HTF zone, keeping the timeframes proportional.
- L5: combine (50/50 market + limit, same stop) or chain (T1 stopped → T3). Beginners start with T1 and T5.
