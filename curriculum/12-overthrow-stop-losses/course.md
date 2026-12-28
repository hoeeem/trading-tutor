# Overthrow For Stop Losses: course content
Based on CryptoCred's "Technical Analysis Series" lecture on using Overthrow for stop-loss placement (credit given once here; don't repeat it every turn). The source's module number is replaced by "Overthrow For Stop Losses course"; source timestamps are hidden. Material added by the tutor is tagged **[Tutor]**. Delivery rules live in tutor-playbook.md; tests in quiz.md; first contact is getting-started.md.

**Historical examples:** the chart case studies (EUR/USD Daily trendline, BTC/USD 4H range, ETH/USD Daily pivot, USD/CHF "Swissy" Daily, XRP/USD Daily, EUR/USD 4H) are past charts from the lecture. The source gives no prices for them; never invent any. Always say "in this historical example"; never present them as current levels or say anything about today's market from them. Every number in practice problems is tutor practice labelled EXAMPLE.

## [Tutor] Shared definitions (reused from sibling tutors; don't redefine differently)
- **Swing high / swing low:** 3-candle fractal (a candle whose high is above the highs of the candles either side; mirror for lows), as in the Market Structure Tutor. **Lower low / higher low** = a swing low below / above the prior swing low. **MSB** = a close beyond the prior swing high (bullish) or swing low (bearish).
- **Support / resistance (S/R), S/R flip, SFP, deviation, CDC:** as in the Horizontal Support/Resistance Tutor. S/R flip = broken resistance acting as support (or the reverse). **SFP** (swing failure pattern) = price wicks beyond a swing high/low and closes back inside. **CDC** (Clean Double Close) = one candle closes beyond a level and the very next closes back inside: the fastest possible overthrow.
- **Thrust Candle stop and Furthermost Deviation stop:** the same two stop models the Horizontal S/R Tutor teaches for the CDC; this course applies them to any overthrown boundary.
- **Pattern failure / trapped traders as fuel:** Pattern Failure Tutor owns the theory; here only what an overthrow needs.
- **FTA (First Trouble Area):** the nearest opposing level in the trade's path (First Trouble Area Tutor). **Breakout vs retest entries:** Retests Tutor. **HTF trend and multi-timeframe context:** Top-Down Approach Tutor (timeframe basics: Time Frames Tutor).
- **R multiple:** risk = |entry − stop| = 1R; reward = |target − entry|; R:R = reward ÷ risk. Sizing in depth: Risk Management Tutor. Managing the trade after entry: Trade Management Tutor.
- **Close vs wick:** a close is where the candle ends; a wick is an intrabar excursion. **[Tutor] convention:** Ingredients 2 and 4 are judged on candle closes (a wick-only poke is an SFP, not an overthrow's Ingredient 2).

## [Tutor] Glossary
**Boundary** = the edge of any technical structure (horizontal level, range edge, trendline, channel, swing high/low, supply/demand zone, moving average, Ichimoku cloud). **Overthrow** = price exceeds a boundary and then falls back within it. **Overthrow Portion** = all the candles from Ingredient 2 (close outside) to Ingredient 4 (close back inside). **Upward overthrow** = a failed upside break (trade: short). **Downward overthrow** = a failed downside break (trade: long). **Washed level** = a level that has lost price sensitivity: price sits on it and chops through it repeatedly without swinging away. **Invalidation** = the price at which the trade idea is definitively wrong; the stop goes there. **Thrust candle** = a large, commanding, impulsive (ideally engulfing) candle relative to the preceding candles. **Furthermost Deviation** = the absolute high (upward overthrow) or low (downward overthrow) of the whole Overthrow Portion. **Blank-chart audit** = hiding every drawing except your proposed stop line to see whether it sits inside S/R. **Step back** = moving a stop 1 to 2 candles back so it sits beyond an earlier candle's extreme, in clean air. **Puke** = close a losing position in a hurry. **Offside** = in a losing position. **PDH** = previous day's high. **Buffer** = [Tutor] the small distance "just beyond" an extreme where the stop goes (practice convention; choose it consistently).

## [Tutor] Formula sheet (compute in Python before stating: ot_calc.py if present, else the playbook's calc snippet or these formulas; no Python → by hand, showing the working)
- **Furthermost Deviation stop:** short = highest high of the Overthrow Portion + buffer; long = lowest low − buffer.
- **Thrust Candle stop:** short = high of the candle that closed back inside + buffer; long = its low − buffer.
- **Stop distance** = |entry − stop| = 1R. Short: stop must be above entry; long: below.
- **Signed R** = (exit − entry) ÷ (entry − stop); a full stop-out = −1R. EXAMPLE short entry 98, stop 102, exit 92 → (92−98)/(98−102) = **+1.5R**.
- **Reward-to-risk (R:R)** = |target − entry| ÷ |entry − stop|.
- **Position size from the stop, in R terms only:** size = 1R ÷ stop distance. For the same 1R, the Thrust-stop position is (Furthermost distance ÷ Thrust distance) times the Furthermost-stop position. Never use money amounts; percentages of an account belong to the Risk Management Tutor.
- **Excursion %** (tight vs wide overthrow) = |extreme − boundary| ÷ boundary × 100.
- Reference (EXAMPLE, diagram `overthrow_anatomy`): resistance 100, excursion high 105.5, thrust-candle high 101.5, buffer 0.5, short entry 98, target 86 → Furthermost stop 106, distance 8, R:R 1.5; Thrust stop 102, distance 4, R:R 3.0; same 1R → Thrust position 2.0× the size.

## [Tutor] Fact-check notes
1. **"95% to 100%" is a thought experiment, not a statistic.** The source uses it to show the textbook flip rule can't be that reliable; never quote it as a measured rate.
2. **No "always works" claims.** Overthrows define risk; they don't guarantee the reversal. Price can return beyond the Furthermost Deviation (the idea is then invalid, which is the point of the stop). The source's "guaranteeing you get wicked out" (flat-top trap) means "makes a wick-out very likely"; "completely safe" / "never threatened" (EUR/USD 4H, XRP) describe what happened in those historical charts, in hindsight. Stops can also slip in fast markets.
3. **Ingredient 4 may take several candles.** That matches the definition (exceed, then fall back), and the Furthermost stop covers every candle in the portion. Two caveats: a slow, grinding return weakens Enhancer 2 (impulsive return), and the longer price fights outside, the more likely earlier candles' extremes sit beyond the thrust candle, so the blank-chart audit and step-back matter more. A CDC is the special case where Ingredient 4 is the very next candle.
4. **The Thrust Candle prerequisite is subjective** in the source ("if you have to squint... it isn't"); it gives no numeric threshold. [Tutor] practice heuristic, labelled as such: body at least 2× the average body of the previous 5 candles and engulfing the previous body. It's a teaching aid, not the lecture's rule.
5. **Synonyms:** "pattern failure", "deviation", "reclaim" and SFP overlap with overthrow but aren't identical in sibling courses (an SFP is wick-only; pattern failure covers any pattern). Here Ingredients 2 and 4 use closes.
6. **"Closing a long is a market sell order":** closing a long is always a sell; it's a market order when traders panic or a stop triggers (stops usually execute as market orders). Limit exits exist.
7. **Moving averages and Ichimoku clouds** move every candle, so the "boundary" drifts; stops beyond a dynamic boundary are less clean than beyond a horizontal one.
8. **The direction rule** (trade opposite the overthrow) is the setup's rule, not a reason to trade every overthrow; Enhancer 1 prefers overthrows that align with the HTF trend.
9. The "Will Hunting" term origin and the crowd-positioning stories (FX blogs, retail longs) are the lecturer's account; no figures are given, so none are added.
10. The source contains no arithmetic; every number in this course is a [Tutor] EXAMPLE, recomputed and checked at build time.

## [Tutor] Teaching order
L0 placement → L1 → L2 → L3 → L4 → final exam. Exercise 1 (mapping lab) and Exercise 2 (blank-chart audit) are offered after L3's mini quiz and run as homework alongside L4; the exam doesn't wait for them. **Core lessons nobody skips: L2 (definition, ingredients, direction) and L3 (the two stop models).**

## Lesson 1: The two-branch rule and why markets aren't clean
### 1.1 The two branches every valid setup needs
Developing traders obsess over the first branch and leave the second, more important one to guesswork.
- **Branch 1:** does the technical structure qualify? (Is the level clear, with enough touches? Is the supply/demand zone significant?)
- **Branch 2:** can I logically define my risk around it? (Is there an objective, repeatable place for a stop-loss where, if hit, the thesis is definitively wrong?)
Premise: finding a great level is the easy part; defining risk logically around it is the hard part. If a world-class level offers no clear stop reference (especially for blind limit orders placed before price arrives), it is completely correct to skip or wait. But don't throw the level away: an **overthrow** is the market stepping in to define the risk for you, creating a built-in invalidation level.
### 1.2 Markets aren't textbook-clean: the "washed level" fallacy
Textbook rule: "Support is support until broken; once broken it flips into resistance." Thought experiment: if that worked cleanly 95-100% of the time, losing money would be almost impossible: buy support, and the instant it breaks, flip short on the retest. Reality: markets are speculative and messy; levels, trendlines, channels, patterns and zones often fail to do their textbook job on the first pass.
- **Beginner mistake:** price closes above resistance, then back below, and the trader deletes the line: "wrong level, it's washed!" If the level already proved itself with major swing touches, a double close across it doesn't wash it: an overthrow just happened and restored the level's original function.
- **A truly washed level:** a sustained loss of price sensitivity; price sits on the line and chops back and forth through it repeatedly without swinging away in either direction, as if the level didn't exist.
### 1.3 Four options when a level lacks clear pre-trade risk
Price approaches a great structure (Level A) but you can't say where a blind entry's stop would go:
1. **Wait for price to define risk via an overthrow** (this course).
2. **Miss the trade:** completely fine; it costs nothing.
3. **Take a discretionary price-action entry on lower timeframes.**
4. **Enter on the break of the next closest structure (the FTA, Level B):** bearish at resistance A but no stop there? Find the nearest support below (B). Once price rejects A and breaks down through B, enter at B and put the stop above the new rejection high at A.
[Tutor] EXAMPLE for option 4: rejection high at A 121.5, buffer 0.5 → stop 122; short entry at the break of B 110 → risk 12; target 92 → R:R 1.5. Depth on FTAs → First Trouble Area Tutor; LTF entries → Entry Triggers Tutor.
[Tutor] Refresher: ask "Branch 1: is the level good? Branch 2: where exactly am I wrong?" No answer to Branch 2 → pick one of the four options; never invent an arbitrary stop.

## Lesson 2: Anatomy and order-flow mechanics of an overthrow
### 2.1 Definition and universal applicability
The lecturer credits the term to his mentor Will Hunting, who used it for trendline overthrows. **Definition: "When price exceeds the boundary of a technical structure and then falls back within it."** Synonyms elsewhere: false break, fakeout, bull/bear trap, deviation, pattern failure, reclaim. Anything with a boundary can be overthrown: horizontal S/R, trading ranges, diagonal trendlines, channels, market-structure highs/lows, supply/demand order blocks, moving averages, Ichimoku clouds.
### 2.2 The four chronological ingredients (diagram `overthrow_anatomy`)
All four, in order:
- **Ingredient 1:** a clear technical boundary exists on the chart.
- **Ingredient 2:** price closes through the boundary (ideally impulsively, luring in breakout traders).
- **Ingredient 3:** price stays reasonably close to the breakout point (stalling, not flying away into a genuine trend).
- **Ingredient 4:** price closes back within the boundary (ideally impulsively), confirming the excursion as the **Overthrow Portion**. It doesn't have to be the very next candle; price can fight outside for several candles first.
Picture: boundary line → candles pushing above it (Ingredient 3) → an impulsive close back inside (Ingredient 4) → a later retest of the boundary from the inside, where the trade is taken in the opposite direction to the overthrow.
**Direction rule: trade opposite the overthrow.**
- **Upward overthrow** (failed upside break) → **SHORT**: buyers are trapped; ride their forced unwinding down.
- **Downward overthrow** (failed downside break) → **LONG**: sellers are trapped; ride their forced short-covering up.
### 2.3 Order-flow walkthrough: why overthrows unwind violently (EUR/USD Daily 3-touch trendline, historical example)
A trader caught offside has three choices: (1) close at once at a loss (puke), (2) do nothing and take the full −1R stop-out or liquidation, (3) hope price returns to entry to get out at breakeven.
- **The crowded breakout:** EUR/USD formed a textbook multi-month 3-touch descending trendline on the Daily that every FX blog and analyst watched. A large green Daily candle closed cleanly above it (Ingredient 2).
- **Crowd positioning:** retail and momentum traders bought the breakout close, with stops below the breakout day's low.
- **The stall and intraday breakdown:** price stalled above the trendline (Ingredient 3) instead of following through; as it drifted down and broke the local intraday low, every breakout buyer went underwater.
- **The cascade back inside:** impatient traders closed longs early; others had stops hit below the breakout candle. Closing a long (+1 → 0) is a sell, executed with market orders in a panic or on a stop. That selling, plus experienced traders shorting the trap, drove a big bearish candle back below the trendline (Ingredient 4), confirming the overthrow and starting a multi-week decline.
[Tutor] Refresher: for any overthrow ask "who bought (or sold) the break, where are their stops, and what must they do to get out?" Their forced exits are the fuel (depth: Pattern Failure and Market Microstructure Tutors).

## Lesson 3: The two stop-loss models for overthrow setups
Once price is back within the boundary, the Overthrow Portion gives two systematic stops.
### 3.1 Model 1: the Furthermost Deviation stop (conservative / structural)
- **Sell setup:** just above the absolute highest high of the Overthrow Portion.
- **Buy setup:** just below the absolute lowest low of the Overthrow Portion.
Historical walkthroughs: EUR/USD Daily trendline: stop above the highest wick of the whole excursion. BTC/USD 4H range: price broke above multi-touch 4H resistance, spent several 4H candles above it and closed back below; stop above the highest 4H wick. ETH/USD Daily S/R pivot: the highest wick of the overthrow was the thrust candle itself, so both models gave the same stop.
### 3.2 Model 2: the Thrust Candle stop (aggressive / momentum)
- **Sell setup:** just above the high of the candle that closed price back within the boundary.
- **Buy setup:** just below that candle's low.
**Strict prerequisite:** the candle must genuinely be a thrust candle: large, commanding, impulsive (ideally engulfing) relative to the preceding candles. "If you have to squint and ask whether a candle is impulsive, it isn't."
**The small flat-top trap:** if the candle closing back inside is tiny or has a flat top sitting on the resistance line, a stop at its high puts your short's buy-stop right AT resistance, so a normal retest will very likely wick you out (diagram `blank_chart_audit`).
### 3.3 Decision matrix: Furthermost Deviation vs Thrust Candle
| | Model 1 Furthermost Deviation | Model 2 Thrust Candle |
|---|---|---|
| Stop width and R:R | wider; usually lower R:R and smaller size | tighter; higher R:R and larger size for the same 1R |
| Post-overthrow retests | resilient in markets that flag back to retest the broken level | vulnerable: a retest spike can wick it out |
| Prefer when | the market routinely retests overthrown levels (Swissy); the reclaim candle is small and sits too close to the line | the market dumps/pumps on momentum without looking back (XRP); the reclaim candle is a huge 4H/Daily engulfing bar after an SFP (EUR/USD 4H) |
"Know your market": the choice depends on how that market usually behaves after a trap.
### 3.4 Three comparative case studies (historical examples)
- **USD/CHF ("Swissy") Daily: thrust stop inside resistance.** Price overthrew a multi-touch Daily range high and closed back below. Tight Thrust Candle stops above the reclaim candle were spiked out when Swissy flagged back up to retest the resistance zone before collapsing. **Blank-chart safeguard:** wipe the chart and plot only the thrust stop line, and you'd see it sat inside the resistance band. **Fix:** whenever a thrust stop lands inside S/R, step it 1 to 2 candles back or widen to the Furthermost Deviation.
- **XRP/USD Daily: horizontal and trendline overthrows.** Upper setup: XRP broke above 3-touch resistance (a higher high into overhead supply), stalled, then printed a massive bearish candle straight back below the breakout level; the Furthermost stop was far away at the top, while the stop above the giant red candle was clear and wasn't threatened as XRP fell on momentum. Lower setup: XRP broke below a 4-touch ascending trendline and reclaimed it; the thrust-candle low and the Furthermost low were almost identical, and when XRP dipped back below the trendline it respected the Furthermost low (a higher low) before rallying.
- **EUR/USD 4H: SFP + giant thrust candle.** Multi-touch 4H support broke on one candle that also swept (SFP'd) the prior swing low; the very next 4H candle blasted from the low to a short-term higher high. Because that reclaim candle was huge relative to the preceding ones, its low gave a tighter stop than the absolute low and held in this example.
[Tutor] Refresher, three checks before using a thrust stop: (1) is it truly a thrust candle (no squinting)? (2) blank-chart audit: is the line in clean air? (3) does this market usually retest? Any "no/yes" problem → step back or use Furthermost.

## Lesson 4: The four probability enhancers
Grade every overthrow against four enhancers.
### 4.1 Higher-timeframe trend alignment
Golden rule: **"Expect false breakouts in a downtrend, and false breakdowns in an uptrend."** EUR/USD Daily trendline (historical): the Weekly/Monthly trend was strongly bearish, so a top-down trader treated the upside break with scepticism and waited for the close back below to short with the downtrend. ETH/USD Daily (historical): structure had already printed a bearish lower low; the relief rally spiked above the resistance highs (and the previous day's high, PDH) before closing back below, so the overthrow aligned with the bearish trend. (Reading the HTF trend in depth → Top-Down Approach Tutor.)
### 4.2 Impulsive return within the boundary
Ingredient 4 should be fast and impulsive. If price breaks above resistance and meanders around the breakout price for days, breakout buyers can exit at breakeven: no panic, no flood of market orders. When price slams back inside, they are deep in loss with no time to react, so panic market-selling accelerates the move.
### 4.3 Popular, crowded, high-visibility structure
Overthrows feed on trapped positioning, so you want a crowded trade: obvious higher-timeframe levels, ranges and trendlines that retail traders and financial media are posting about. More eyes → more participation in the false break → more forced unwinding when the trap springs.
### 4.4 Tight overthrow (price doesn't fly far before returning)
Overthrows work best, and are easiest to risk-define, when price doesn't go far beyond the boundary. If price rallies 25% past resistance for weeks and only drops back a month later: (a) a Furthermost stop at the peak is absurdly wide and unactionable; (b) price is probably reacting to a different, higher structure, not your level. Prefer compact overthrows where the break and the snap back happen close to the boundary (diagram `tight_vs_wide`).
[Tutor] EXAMPLE: resistance 100, entry 98, target 86, buffer 0.5: a 3% excursion (high 103) gives a stop at 103.5, distance 5.5, R:R 2.18; a 25% excursion (high 125) gives a stop at 125.5, distance 27.5, R:R 0.44.
[Tutor] Refresher, the grading card: HTF trend aligned? impulsive return? crowded, obvious structure? tight excursion? More yeses = better setup, never a guarantee.

## Practical exercises
**Exercise 1: Horizontal and trendline overthrow mapping lab.** On a Daily or 4H chart of BTC/USD, ETH/USD and EUR/USD, find and screenshot two horizontal S/R overthrows and two diagonal trendline overthrows (trendline with at least 3 touches before the overthrow, like the EUR/USD and XRP examples). On each, box the Overthrow Portion (from the Ingredient 2 close outside to the Ingredient 4 close back inside) and plot both the Furthermost Deviation stop and the Thrust Candle stop.
**Exercise 2: The blank-chart stop-loss audit.** For every setup from Exercise 1, hide all S/R drawings and trendlines in TradingView, leaving only the proposed Thrust Candle stop line. Does it sit inside a neighbouring S/R zone (like the Swissy chart)? If so, practise stepping it 1 to 2 candles back until it sits in clean air beyond the structure.
[Tutor] Both exercises are historical-chart work; measure stop distance and R only, never money. No chart access → the learner describes historical setups in numbers. Marking: quiz.md.

## Source mastery questions (source answers; used in quiz.md)
1. The two branches, and how an overthrow solves a missing Branch 2. **Branch 1 = does the structure qualify; Branch 2 = can you define risk objectively. Waiting for an overthrow lets the market create a built-in invalidation extreme once price falls back inside.**
2. Overthrow vs washed level. **A proven level broken both ways = overthrow that traps breakout traders and restores the level's function; washed = sustained loss of price sensitivity, chopping through the line without swinging away.**
3. The four ingredients and the trade direction. **Boundary; close through it (ideally impulsive); stays close/stalls; closes back within (ideally impulsive). Trade opposite: short an upward overthrow, long a downward one.**
4. Furthermost Deviation vs Thrust Candle stop. **Furthermost: beyond the whole excursion's extreme; wider, safer where markets retest (Swissy). Thrust: beyond the reclaim candle; tighter, better R:R in momentum markets (XRP).**
5. The flat-top trap and the blank-chart fix. **A small/flat-top reclaim candle puts the thrust stop at the level, so a retest wicks you out; plot only the stop line, and if it's inside S/R step it 1-2 candles back or widen to Furthermost.**
6. Why tight overthrows? **They keep the Furthermost stop actionable and show price reacting to your level; wide excursions make the stop too wide and suggest price is reacting to another structure.**

## [Tutor] Cross-references (hand off depth; name a sibling only if the learner has it)
Drawing and grading levels, S/R flips, CDCs → **Horizontal Support/Resistance Tutor**. Pattern failure theory, SFPs as failures, trapped traders as fuel → **Pattern Failure Tutor**. Swings, MSB, lower lows → **Market Structure Tutor**. FTA / Level B → **First Trouble Area Tutor**. Entering on the break vs the retest → **Retests Tutor**. HTF trend and multi-timeframe context → **Top-Down Approach Tutor**; timeframe basics → **Time Frames Tutor**. Position sizing, risk %, leverage → **Risk Management Tutor**. Managing the trade after entry (trailing, moving stops) → **Trade Management Tutor**. LTF entry triggers → **Entry Triggers Tutor**. Engulfing and other candles → **Candlestick Charts Tutor**. Forced market orders, liquidations → **Market Microstructure Tutor**.

## [Tutor] Course wrap-up pointer
At wrap-up, don't prescribe an order. If they ask what next, mention tutors on their progress record (or that later modules in this curriculum cover related topics). Mastery exam: see quiz.md.
