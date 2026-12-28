# First Trouble Area (FTA): course content
Based on CryptoCred's lecture "Technical Analysis Series - First Trouble Area (FTA)" (Part I of his FTA and Trade Management material), building on the FTA idea popularised by Trader Dante (credit given once here; don't repeat it every turn). Source timestamps are hidden; the source's module number is replaced by "FTA course". Material added by the tutor is tagged **[Tutor]**. Delivery rules live in tutor-playbook.md; tests in quiz.md. Part II (active trade management: journal audit, managing losers, time decay, trailing vs fixed targets, the 35/40 rule, the Dead Zone) is taught by the separate **Trade Management Tutor** (../15-trade-management/course.md).

**Historical examples:** every price below (BTC $6,000 / $6,300, the $8.7k–$9.6k range with 10.5k and 7.6k targets, ETH $216 / $230, the BCH/BTC and ETH/BTC ranges, the "$2,000 crash") comes from older market cycles in the lecture. They teach the logic only. Always say "in this historical example"; they are never current levels.

## [Tutor] Shared definitions (reused from sibling tutors; don't redefine differently)
- **Swing high / swing low:** 3-candle fractal (a candle whose high is above the highs of the candles either side; mirror for lows), as in the Market Structure Tutor. **Higher Low (HL)** = a swing low above the prior swing low. **MSB (Market Structure Break)** = a close beyond the prior swing high (bullish) or swing low (bearish).
- **Support / resistance (S/R), S/R flip, SFP, deviation, CDC:** as in the Horizontal Support/Resistance Tutor. S/R flip = broken resistance acting as support (or the reverse). SFP (swing failure pattern) = price wicks beyond a swing high/low and closes back inside. CDC (Clean Double Close) = a 2-candle trap: one candle closes beyond the level, the very next closes back inside.
- **Timeframe basics** (HTF/LTF, native timeframe, a level "belongs" to the highest timeframe where it is clear): Time Frames Tutor. **R multiple:** reward ÷ risk, risk = |entry − stop|, reward = |target − entry|; sizing in depth: Risk Management Tutor.

## [Tutor] Glossary
**FTA (First Trouble Area)** = the nearest reasonable S/R in the path of price where a move is likely to meet friction (resistance overhead for longs, support underfoot for shorts). **TP FTA / FTA #2** = take-profit FTA on the trade's native timeframe. **Management FTA / FTA #1** = the first significant intermediate obstacle, usually one timeframe lower. **Entry FTA** = a nearby FTA whose break is used as an entry trigger. **HTF** = higher timeframes (1M, 1W, 1D); **LTF** = lower timeframes (4H, 1H, 15m…). **Native timeframe** = the timeframe the trade idea came from. **R / R-multiple** = distances measured in units of the original risk. **Breakeven (BE)** = stop moved to the entry price. **Trail** = moving the stop behind new structure. **Partial** = closing part of a position. **Compound / pyramid** = adding to a winner. **First-Test-Best-Test** = a fresh HTF level being tested for the first time, usually the strongest reaction. **Swing Trade Graveyard** = the 4-step pattern in 5.2. **Liquidity void / inefficiency** = a zone price moved through fast with little trading, where slippage can be large. **Partial** and **compound** are named here only; sizing them is Risk Management / Trade Management material.

## [Tutor] Formula sheet (compute in Python before stating; fta_calc.py)
- Risk per unit = |entry − stop|; planned R = |target − entry| ÷ risk.
- Open profit in R = |price now − entry| ÷ original risk. Profit locked by a trailed stop = |trail stop − entry| ÷ original risk.
- Entry-FTA price paid = |FTA − HTF level|; as a share of the move = price paid ÷ |target − HTF level|.
- Evolved R, % of target and R saved belong to the Trade Management Tutor; if asked, give the one-line idea and point there.

## [Tutor] Fact-check notes (all numbers checked in Python, fta_check.py)
1. Lesson 3 Scenario B lists three options; the source diagram shows two (trail, compound). Both kept: "do nothing" is the context-dependent third.
2. The Graveyard diagram's "you just BOUGHT resistance" means the breakeven buy-stop on a short fills at the resistance entry; the EXAMPLE numbers keep the retest above entry but below the original stop.
3. Spelling made en-GB ("recognising"); stray part-numbering markers removed. No numerical errors found in Part I. (The Part II 0.14R = 5 ÷ 35 note lives in ../15-trade-management/course.md.)

## [Tutor] Teaching order
L0 placement → L1 → L2 → L3 → L4 → L5 → final exam. Practical Exercise 1 set after L3's mini quiz (timeframe check added after L5); long homework, checked each session.

---
## Lesson 1: Defining the First Trouble Area (FTA) & its three core functions
### 1.1 Working definition & underlying philosophy
FTA stands for First Trouble Area: a concept originally popularised by Trader Dante and expanded by CryptoCred into a multi-purpose structural framework.
- **Definition:** the nearest reasonable support or resistance structure in the path of price where a move is likely to encounter friction, stall, or reverse.
  - When rallying / in a long position: FTA is the nearest reasonable resistance structure overhead.
  - When falling / in a short position: FTA is the nearest reasonable support structure underfoot.
- **Why arbitrary R-multiple targets fail:** many developing traders establish a logical entry and a structural stop-loss, but then drag their TradingView take-profit box into thin air solely to hit an arbitrary "2R" or "3R" target. The market does not know or care about your entry price or your desired R-multiple.
- **The symmetry of entry and exit:** if you entered a trade at a structural turning point (e.g. support), your reason for exiting or managing that trade should be governed by the opposing structural turning point (resistance). We never take opposing levels for granted; an FTA marks the exact coordinate where probabilities may shift against your position and where you must pay attention.
### 1.2 The three distinct use cases of the FTA framework
Rather than being just a static take-profit line, FTA serves three separate operational roles across the lifecycle of a trade:
1. **FTA for profit taking:** setting objective, replicable take-profit orders on the native timeframe of the setup.
2. **FTA for trade management:** using intermediate (usually lower-timeframe) obstacles between your entry and your macro target to generate active trade-management signals.
3. **FTA for trade entry:** using a break of the First Trouble Area as a confirmation entry trigger when the primary support/resistance level is too beaten-up or uncertain to trade blindly.
[Tutor] Refresher: picture a ladder of levels above a long. FTA asks "what's the first rung price will bump into?" and then: is that rung my exit (role 1), my checkpoint (role 2), or my proof to get in (role 3)?

## Lesson 2: Use case 1, FTA for profit taking (native-timeframe targets)
### 2.1 The same-timeframe target rule
When using FTA to set your take-profit target, the FTA is determined on the exact same timeframe as the trade idea itself:
- Bought Daily support → take-profit FTA is the nearest reasonable Daily resistance.
- Sold Weekly resistance → take-profit FTA is the nearest reasonable Weekly support.
Chart walkthroughs from the lecture (historical examples):
- **ETH/USD (Daily, $216 support to $230 resistance):** after establishing a long around the $216 Daily support breakout/retest structure, the nearest Daily resistance overhead is the prior support-turned-resistance pivot at $230, an objective, pre-defined Daily FTA take-profit target.
- **ETH/BTC (Daily, range low to range high):** buying the Daily lowest-close support at the bottom of the range and setting the take-profit order at the Daily highest-close resistance at the top of the range.
### 2.2 Psychological protection against mid-trade greed
Having a pre-defined FTA take-profit order resting in the book protects you from your own worst instincts. When a long trade is in deep green P&L and surging toward resistance on large green candles, euphoria and FOMO kick in, tempting you to pull your take-profit order right at the top of the move. Trusting your pre-trade FTA calculation enforces systematic profit extraction.
### 2.3 Avoiding the two timeframe extremes ("trading crumbs" vs "mushroom clouds")
Critics often misunderstand FTA and claim: "If you always take profit at the First Trouble Area, it's impossible to swing trade or catch big moves!" That criticism confuses Trade-Management FTA with Take-Profit FTA. To keep your targets calibrated, avoid two common extremes:
1. **Extreme 1: trading crumbs at high-timeframe levels.** If you short a major Weekly resistance level, it would be absurd to fully close your Weekly swing trade at a 15-minute support level sitting $10–$20 below your entry. If a Weekly level is going to do its job, it will produce a Weekly-sized move and obliterate minor 15m, 1H and 4H levels along the way until it reaches the next Weekly support FTA.
2. **Extreme 2: expecting "mushroom clouds" from low-timeframe levels.** Conversely, if you short a minor 15-minute trendline breakdown, do not expect a $2,000 macro crash that slices straight through major Daily support underfoot. Match the expected effect size of your target to the timeframe of your entry structure.

## Lesson 3: Use case 2, FTA for trade management ("Two FTAs at Work")
### 3.1 The architecture of "Two FTAs at Work"
When executing a higher-timeframe swing trade (e.g. from Weekly support to Weekly resistance), there is usually a massive price gap between your entry and your ultimate target, and sitting inside that gap will be an intermediate Daily (or 4H) resistance level. In any macro swing trade you therefore have two FTAs operating simultaneously (diagram `two_ftas`):
- Top: **Weekly resistance = FTA #2 (take-profit target)**. Middle: **interim Daily resistance = FTA #1 (trade management)**. Bottom: **Weekly support = swing trade entry**.
- Scenario B: breaks Daily FTA → confirms Weekly thesis; trail stop up under Daily FTA, or compound/add to position. Scenario A: fails to break Daily FTA → signals weakness / not ready to expand; aggressive: close trade early in profit; conservative: stomach a retest of entry.
- **FTA #1 (Trade Management FTA):** the first significant intermediate obstacle between your entry and your target, typically one timeframe lower than your trade idea (e.g. a Daily level inside a Weekly swing, or a 4-Hour level inside a Daily swing).
- **FTA #2 (Take-Profit FTA):** your ultimate swing objective on the same native timeframe as your trade idea (e.g. the opposing Weekly or Daily boundary).
### 3.2 The underlying premise: timeframe precedence must prove itself
If your Weekly swing thesis is correct and price is genuinely going to travel from Weekly support A to Weekly resistance B, price MUST be able to overcome and break the intermediate Daily resistance (FTA #1) along the way. Watching how price reacts at FTA #1 gives you an objective binary decision tree:
**Scenario A: price FAILS to break the management FTA.** If your Weekly long hits the interim Daily resistance (FTA #1), stalls out and starts rejecting downward, the market is telling you higher-timeframe precedence is failing to assert itself: the asset is either weak or not ready to break out yet. Two actionable signals:
1. Aggressive management action: manually close the trade early (locking in your partial swing profit at FTA #1 rather than riding it all the way back down).
2. Conservative management action: prepare to stomach a full retest of your original entry structure (recognising that rejection at FTA #1 almost always sends price back to retest the origin support before a second attempt).
- *Chart proof, BCH/BTC Weekly (historical example):* price bounced off a major multi-month Weekly support floor. Because the very first nearby Weekly pivot offered almost zero room for a swing trade, the true take-profit FTA was the upper Weekly range high, while the nearby Weekly/Daily pivot acted as the management FTA. Price rallied to the management FTA and stalled there for three consecutive weeks, failing to break through. That 3-week stall gave an unmistakable management signal to exit in profit (or brace for a full round-trip) before BCH rolled over and dropped all the way back to the range low.
**Scenario B: price SUCCEEDS in breaking the management FTA.** If your trade blasts cleanly through the intermediate management FTA and flips it into support (for a long) or resistance (for a short), your macro thesis is validated. Three management options:
1. Trail your stop-loss to new structural invalidation: move your stop from the original entry all the way up/down behind the price action at the newly broken management FTA, locking in profit behind real structure rather than an arbitrary breakeven line.
2. Compound / add to the position: use the S/R flip of the broken management FTA to pyramid into the winning trend.
3. Do nothing (context-dependent): if breaking the management FTA only puts you at +1R, sitting on your hands is fine; if you are in a 5R macro trade and breaking FTA puts you up +3R, doing nothing is complacent: trail your stop behind the broken FTA.

## Lesson 4: Use case 3, FTA for trade entry (confirmation via FTA break)
### 4.1 When to use a break of FTA as your entry trigger
What do you do when price is at a higher-timeframe S/R level, but trading directly at the level is unfavourable?
- Perhaps the support floor has already been hammered 4 or 5 times and looks "beaten up" and weak.
- Perhaps there is a dangerous liquidity void/inefficiency directly below the level where a stop-out would cause massive slippage.
- Or perhaps price is floating in the middle of a choppy range where you have zero edge until a boundary gives way.
Instead of a blind limit order on a questionable level, apply FTA for trade entry. **The internal monologue (BTC $6,000, historical example):** "$6,000 is Weekly support, but I am not comfortable buying it blindly because it has been tested too many times; I need more proof. If a bounce off $6,000 Weekly support is genuine, it should have zero trouble breaking the nearby Daily resistance (FTA) at $6,300. Therefore, I will skip buying $6,000 and enter long on a confirmed break of the $6,300 FTA."
### 4.2 Distance nuance & the confirmation trade-off
- **Ideal distance, entry FTA vs management FTA:** for trade entry you want the FTA reasonably close to the main HTF structure so you don't give up half the move waiting for it to break. For trade management you want the FTA further away (near mid-range) so the trade has breathing room before you intervene.
- **The built-in trade-off:** entering on a break of FTA is the only intellectually honest form of "waiting for confirmation", and the price you pay for higher probability and peace of mind is a worse entry price ($6,300 instead of $6,000).
- Chart walkthroughs (historical examples): (1) **BCH/BTC, cluttered range low:** the range low had been tested 4 times and sat right underneath a nearby resistance lid, so buying the bottom was messy. Waiting for a break above the nearby FTA resistance opened a clean vacuum ("inefficiency") all the way to the upper Weekly target. (2) **BTC/USD Weekly range $8,700–$9,600:** while Bitcoin chopped sideways between 8.7k and 9.6k, rather than getting chopped up inside the range, waiting for a break of the 9.6k upper FTA (to target 10.5k+) or of the 8.7k lower FTA (to target 7.6k) kept capital safe until participation shifted.

## Lesson 5: Timeframe alignment matrix & the "Swing Trade Graveyard"
### 5.1 Master timeframe pairing matrix for all three FTA roles
When classifying any level, always defer to the **highest** timeframe on which it is clearly visible (e.g. visible on the 4H and Daily but invisible on the Weekly → a Daily level).
| Trade idea timeframe | Role 1: TP FTA | Role 2: management FTA | Role 3: break of FTA for entry |
|---|---|---|---|
| Monthly (1M) | Nearest Monthly opposing structure | Interim Weekly structure (or same-TF Monthly if crowded) | Break of nearby Weekly or Daily FTA |
| Weekly (1W) | Nearest Weekly opposing structure | Interim Daily structure (or nearby Weekly, as on BCH) | Break of nearby Daily or intraday (4H) FTA |
| Daily (1D) | Nearest Daily opposing structure | Interim intraday (4H / 1H) structure | Break of nearby intraday (4H / 1H) FTA |
### 5.2 The "Swing Trade Graveyard" (why breakeven before FTA breaks destroys swing traders)
One of the most important rules in CryptoCred's curriculum: **"If you are trading a First-Test-Best-Test HTF level and a reasonable Management FTA has NOT YET been broken, you MUST be prepared to stomach a retest of your entry!"** (diagram `graveyard`: HTF resistance, you enter short here; 1. initial drop, you panic-move stop to breakeven; 2. bounces at LTF FTA, not broken yet; 3. normal retest of HTF entry stops you out at breakeven, you just BOUGHT resistance; 4. true macro move happens WITHOUT YOU and breaks FTA.)
The 4-step Graveyard sequence (Trader Dante / CryptoCred classic):
1. You short a major higher-timeframe resistance level.
2. Price prints an initial scary-looking bearish candle away from resistance. Excited, you prematurely move your stop to breakeven (your entry price) before price has broken the first intermediate lower-timeframe FTA.
3. Price hits the LTF FTA, fails to break it on the first try, and naturally bounces back up to retest your HTF resistance entry.
4. Your breakeven stop triggers (you just executed a buy market order right at HTF resistance!), kicking you out seconds before the second drive smashes through the FTA and delivers the entire macro collapse without you.
**The fix:** never move your stop to breakeven on the very first intraday reaction off a Weekly or Daily level. Wait until price actually breaks the intermediate management FTA before trailing your stop.

## Practical exercise (FTA course)
### Practical Exercise 1: mapping "Two FTAs at Work" on 5 macro swing setups
1. Open a Weekly (1W) or Daily (1D) chart of BTC/USD, ETH/USD or SOL/USD and identify 5 clean historical swing setups from major support to major resistance.
2. On each chart, plot and label two lines: **Line 1 (FTA #1, trade management):** the first standout intermediate obstacle one timeframe lower (e.g. Daily resistance inside a Weekly trade, or 4H inside a Daily trade). **Line 2 (FTA #2, take profit):** the opposing structural boundary on the same native timeframe as the entry.
3. Inspect what happened when price reached FTA #1: if it failed and stalled, did it later revisit the original entry price (confirming the retest rule)? If it broke FTA #1, mark the exact structural swing point at FTA #1 where you would trail your stop.

## [Tutor] Course wrap-up pointer
The lecture's continuation is Part II, trade management. There is no prescribed order between tutors: if the learner asks what to study next, mention the tutors on their progress record; name the Trade Management Tutor (journal audits, cutting losers, time-based exits, trailing vs fixed targets) only if the learner says they have it (you may ask once). Mastery exam: see quiz.md.
