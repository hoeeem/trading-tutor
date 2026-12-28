# The Top-Down Approach to Trading: course content
Based on CryptoCred's lecture "Technical Analysis Series - Top Down Approach to Trading" (credit given once here; don't repeat it in every turn). The source's two versions are merged into one course; source timestamps are hidden. Material added by the tutor is tagged **[Tutor]**. Delivery rules live in tutor-playbook.md; tests in quiz.md.

**Historical examples:** every price below (SPX 4310, BTC $25k and $19k, ETH $1,200 / $1,400–1,440 / $1,900, SOL $15, LINK $9, CHZ $0.28) comes from the 2022 market. Always say "in this historical example"; these are not current levels. [Tutor] fact notes: ETH's 2018 cycle high was about $1,420, matching the $1,400–1,440 zone; in the Merge-rally example ETH pushed above $1,900 Weekly resistance (the source's "deviation") before the reversal.

## [Tutor] Shared definitions (reused from sibling tutors; don't redefine differently)
- **Swing high / swing low:** 3-candle fractal (a candle whose high is above the highs of the candles either side; mirror for lows), as in the Market Structure Tutor.
- **Market Structure Break (MSB):** a close beyond the prior swing high (bullish, prints a Higher High) or swing low (bearish), as taught by the Market Structure Tutor. Higher Low (HL) = a swing low above the prior swing low.
- **Support / resistance (S/R), S/R flip, SFP, deviation, CDC (Clean Double Close):** as in the Horizontal Support/Resistance Tutor. SFP (swing failure pattern) = price wicks beyond a swing high/low and closes back inside. Deviation = closes outside a range, then back inside. CDC = close beyond a level, then a second close confirming (the source's quick form: "close above / close below").
- **Timeframe basics** (what a 4H candle is, native timeframe, candle-count equivalence): Time Frames Tutor.
- **R multiple:** reward ÷ risk, where risk = |entry − stop| and reward = |target − entry|. Risk Management Tutor owns sizing in depth.

## [Tutor] Glossary
HTF = higher timeframes (Monthly 1M, Weekly 1W, Daily 1D). LTF = lower timeframes (4H, 1H, 15m, 5m, tick). Bias = expected direction from the HTF. Confluence = several independent reasons pointing the same way. Invalidation = the price that proves the idea wrong (where the stop goes). Shelf = a small local consolidation/range. Origin shelf = the last consolidation that launched the push into a high (or low). Breaker = an origin shelf that broke and flipped (concept credited in the source to Trader Mayne). Backside = the retest of the underside of a broken shelf/level. Scratch = exit at about breakeven. Expectancy / EV = average R per trade. "No man's land" = mid-range, away from any HTF level. Daily Open = the price at the start of the daily candle (crypto: 00:00 UTC). Notional = position size × price.

## [Tutor] Formula sheet (always compute in Python before stating)
- Risk per unit = |entry − stop|; R = |target − entry| ÷ risk per unit.
- Position size (units) = $ risk ÷ risk per unit; notional = units × entry.
- Expectancy (R) = win% × avg win R − loss% × avg loss R.
- Worked EXAMPLE (verified, td_check.py): $10,000 account, 1% risk = $100. HTF limit order: entry 100, stop 92, target 140 → risk 8, 5R, 12.5 units, $1,250 notional (8% stop). LTF trigger on the same idea: entry 95, stop 93, target 140 → risk 2, 22.5R, 50 units, $4,750 notional (2.11% stop). Same $100 risk, 3.8× the notional, 4.5× the R. That's the Golden Goose.

## [Tutor] Teaching order
L0 placement → L1 → L2 → L3 → L4 part A (CS1–CS3) → L4 part B (CS4–CS7) → L5 → final exam. Exercises: A-Ex1 after L4A, A-Ex2 after L3, B-Ex1 after L4B, B-Ex2 (10-day live tracker) set as homework after L5.

---
## Lesson 1: Defining the top-down approach and the HTF vs LTF spectrum
### 1.1 Core definition and purpose
A top-down approach is the synthesis of higher timeframes (HTF) and lower timeframes (LTF) to analyse and execute in the market. Its goal is a multi-timeframe map, so intraday price moves are read in their proper structural context instead of being chased in isolation.
**The foundational walkthrough (contextualising a pullback):**
1. Price drops into a major Weekly support level.
2. Viewed through a Daily lens, price bounces from that Weekly floor and prints a Daily bullish MSB (a Higher High). Weekly support and Daily structure are now stacked bullishly.
3. Price then pulls back. Seen alone on a 5m, 15m or 1H chart it looks terrifyingly bearish: supports break, red candles stack.
4. **The top-down shift:** overlay the Weekly + Daily bullish context and the LTF breakdown stops making you bearish and makes you bullish, because that LTF bearish structure is the very mechanism delivering price into a Daily Higher Low buying opportunity.

### 1.2 Do you strictly need a top-down approach?
Honestly, no, not strictly.
- **Pure LTF scalpers:** buying 5m support and selling 5m resistance for a <1% rotation can technically work in isolation whatever the Monthly is doing. But a top-down filter dramatically boosts LTF setup win rate and confluence.
- **Pure HTF swing traders:** buying Daily/Weekly support and selling Daily/Weekly resistance, 5m noise doesn't change the macro thesis. But dropping to LTFs lets you tighten invalidation, sharpen timing and significantly increase position size.

### 1.3 HTF vs LTF reference matrix
| Attribute | HTF | LTF |
|---|---|---|
| Canonical timeframes | Monthly, Weekly, Daily | 4H, 1H, 15m, 5m, tick |
| Primary role | Directional bias and macro structure | Execution, timing triggers, tightening stops |
| Signal speed/frequency | Slower, fewer setups (days/weeks per candle) | Fast, many setups (quicker feedback and journal data for newer traders) |
| Clarity | Low ambiguity/noise: few candles make major levels obvious | High ambiguity/noise: thousands of candles, easy to get lost in minor levels |
| Move size/resolution | Larger moves, longer resolution (e.g. 2–4 days waiting at a Daily level) | Smaller rotations, rapid resolution |

## Lesson 2: The two core top-down execution frameworks
They overlap in practice, but there are two distinct workflows.
### Framework 1: HTF areas as a filter for LTF setups ("LTF-first")
- **Mechanic:** you have a staple LTF setup (e.g. Monday Range sweeps, Daily Open pivots, LTF S/R breakdowns, 15m SFPs). Instead of firing it blindly mid-range, you only take it when price is inside an aligned HTF level.
- **Spine alignment rule:** bullish LTF setups only at HTF support; bearish LTF setups only at HTF resistance, every timeframe aligned like vertebrae in a spine.
### Framework 2: LTFs to execute on HTF ideas ("HTF-first", the Golden Goose)
- **Mechanic:** the idea starts on the M/W/D chart ("short this Weekly resistance zone", "buy this Daily support zone"). Instead of a wide blind limit order across the whole zone, zoom into 4H/1H/15m for a precise entry trigger and tight invalidation.
- **Why it's the Golden Goose:** the large expansion of an HTF move plus the tight stop of an LTF entry supercharges the R multiple and allows a larger notional position for the same dollar risk. (See the formula-sheet EXAMPLE: 5R → 22.5R, $1,250 → $4,750 notional, same $100 risk.)
- **[Tutor] Exam naming:** the source's exam calls Framework 1 "Model 1" and Framework 2 "Model 2"; treat the names as equivalent.

## Lesson 3: The Daily Open pivot (real-time candle visualisation)
### 3.1 Mapping the Daily Open
On TradingView switch to the Daily chart (or use a session/Daily Open indicator), hover the current day's candle, read the Open (O) in the top-left OHLC readout (crypto: the 00:00 UTC price) and draw a horizontal line across your intraday chart. The same logic applies to the Weekly Open and Monthly Open.
### 3.2 Visualising the HTF wick vs body phase in real time
Every day has a Daily Open, so trading crosses of it blindly has a terrible win rate (random 50/50 chop). The edge appears only when the Daily Open interacts with an HTF S/R zone or a clear Daily directional bias.
1. **Bearish Daily Open pivot (wick above, body below).** Context: price at HTF resistance, or a strongly bearish Daily/macro bias. Sequence: after the open price rallies above it into HTF resistance, is rejected, and drops back below the open, flipping it into resistance. Visualisation: the early push printed today's **upper wick**; once back below the open you're in the bearish **red body expansion** phase.
2. **Bullish Daily Open pivot (wick below, body above).** Context: price at HTF support, or poised for a high-conviction Daily breakout (e.g. coiling tightly beneath a "cooked" resistance ceiling ready to expand). Sequence: after the open price flushes below it into HTF support, gets absorbed, and reclaims/holds above the open. Visualisation: the flush printed the **lower wick**; the reclaim starts the bullish **green body expansion**.
Two phases: Phase 1 sets the wick (move against the expected direction across the open); Phase 2 is the pivot trigger (cross back over the open).
- [Tutor] Execution summary (from the exam answer): short when price rejects and drops back below the open, using the open/resistance as a ceiling; mirror for longs.

## Lesson 4: The seven case studies (all historical, 2022)
### Part A
**CS1 S&P 500, 4H, 4310 Monthly resistance.** Setup: shorting 4H support-shelf breakdowns (breakdown + retest). Left side (before the HTF level): trending up toward 4310 it formed three 4H shelves that broke on 4H/1H closes; shorts got trapped every time as price stair-stepped higher ("no man's land" against an uptrend). Right side: the moment SPX tapped 4310 Monthly resistance, order flow flipped; on the way down the identical setup printed three times with clean underside retests and vertical drops. Lesson: the setup didn't change (0/3 vs 3/3); only the HTF location changed.
**CS2 BTC, $25k Daily resistance SFP + momentum divergence.** Setup: shorting intraday range breakdowns and failed breakouts (overthrows/deviations). Before $25k, shorting support breakdowns or multi-high deviations in the lower consolidation got stopped repeatedly. At $25k, price rallied into the major Daily swing high and printed a Daily SFP (spike above the Daily high, close back below) with multi-drive momentum divergence. Once that rejection locked in, the next intraday shelf breakdown + retest rolled into a big cascade.
**CS3 ETH, $1,200 Daily breakout + 1H Daily Open pivot.** HTF: ETH repeatedly pressing major Daily resistance after reclaiming $1,200; resistance looked "cooked"; Daily bias pointed up. LTF (1H): on the breakout day price dipped briefly below the Daily Open to form the lower wick inside support, then reclaimed the open; buying the reclaim gave a near-zero-drawdown entry into a multi-day expansion.
### Part B
**CS4 SOL, $15 Weekly/Daily underside retest + 1H Daily Open pivot.** HTF: SOL closed below $15 on Weekly and Daily, then rallied back for a bearish underside S/R-flip retest. LTF (1H): (1) price pushed above the Daily Open into the $15 Weekly resistance zone and was rejected back below the open; (2) later that day a second push ("a nice kiss") retested the underside while keeping the first swing high intact, then collapsed impulsively; (3) entering on the first Daily Open drop with invalidation above the initial rejection high stayed safe through the second retest, or allowed adding.
**CS5 BTC, $19k fresh Weekly support (multiple LTF setups).** First fresh test of $19k Weekly support. Weekly levels need room to wick/deviate on LTFs, so the whole sub-$19k pocket was a bullish HTF zone. Three LTF bullish triggers fired and all worked: (1) equal-lows poke / SFP (Trader Dante's term): deep equal lows swept with zero bearish acceptance, closed back above, trapping breakout shorts; (2) intraday S/R flip: broke local resistance, held it as support on the pullback; (3) macro range reclaim: reclaiming the Weekly line turned the sub-$19k consolidation into a giant Weekly lower wick. Dual benefit: LTF win rate above a coin toss AND a Weekly-sized move attached to a tight LTF risk box.
**CS6 ETH, $1,900 Weekly resistance "Merge top" (origin shelf / breaker, Trader Mayne's concept).** Earlier, shorting a 4H deviation mid-air before $1,900 got run over. At $1,900: (1) when price pushes above Weekly resistance on the 4H then drops back below (HTF deviation), backtrack to the final 4H consolidation shelf that launched the push; (2) don't buy that shelf even though it looks like support, because price just rejected Weekly resistance; (3) wait for the origin shelf to break and flip to resistance, then short the backside retest. Backside advantage: no top-tick sniping; a Weekly rejection gives a multi-hundred-dollar drop, so a "late" entry still captures the meat, invalidation above the engulfing candle or swing high.
*Companion: ETH $1,400–1,440 (prior 2018 cycle high / macro range-low support).* ETH dumped into it aggressively; on the 1H without context it looked like a breakdown and a 1H trader would have shorted the bottom. With context: the breakdown failed to follow through, price reclaimed the hourly level (CDC style), retested it, then reclaimed the Daily Open and local resistance for a secondary S/R flip: back-to-back long entries, invalidation at the low of the day, multi-day expansion.
**CS7 LINK, $9 Daily range high.** Rallied into Daily resistance, pushed above the Daily Open, printed a 1H SFP and a 15m CDC (close above, close below) plus a Daily Open drop: three LTF short triggers, tight invalidation just above the spike high.
*Companion: CHZ $0.28 Daily/Weekly range high (messy second attempt).* At $0.28 CHZ formed a 1H shelf, pushed above, dropped back below, retested the underside and sold off: a fine 1H scalp. Holding for a Weekly target with a tight stop above the first 1H spike high, price rallied a second time and wicked out the stop. Points: HTF levels take longer to resolve and print several 1H spikes ("Wick City" on the Daily); a stop-out/scratch on attempt 1 doesn't kill the Weekly resistance. Re-apply the same rule: box the new 1H shelf that launched the second spike, wait for the break back below it, short the backside retest (breaker), which preceded a large macro collapse.

## Lesson 5: Advanced operational nuances and the journal audit
### 5.1 Accepting LTF noise and taking scratches at HTF zones
Zooming into 15m/1H at a Weekly level adds noise. The price of chasing a 5R–10R macro move with a tight 1H stop is that the first intraday impulse isn't always the one that rolls the market. Keep a cool head, accept breakeven scratches or small −1R stops on attempt 1, and be ready to fire attempt 2 when the level re-triggers. Budget for this mentally and financially. [Tutor] EXAMPLE: −1R on attempt 1 then +5R on attempt 2 = net +4R; two −1R attempts then +6R = net +4R.
### 5.2 Auditing whether top-down improves your expectancy
Verify in your journal that it increases net EV rather than sabotaging your natural style.
- **Pure LTF trader hurt:** profitable scalpers look at Weekly charts, get married to macro targets, hold 5m scalps too long and round-trip winners into losses. If your LTF strategy prints on its own with quick rotations, don't force every trade into a multi-week swing.
- **Pure HTF trader hurt:** profitable Daily/Weekly swing traders drop to 15m to "optimise" entries, get chopped by noise (wicked out three times), and miss the Weekly move a simple Daily limit and Daily stop would have caught.
- **Rule:** keep a top-down workflow only if your journal proves it raises net +EV.
- [Tutor] EXAMPLE: a scalper at 55% wins, +1.2R avg win, −1R loss = +0.21R/trade; holding too long drops avg win to +0.4R → −0.23R/trade. Journal comparison shows it.

---
## Practical exercises (four)
**A-Ex1 "Left side vs right side" setup audit.** Pick one simple LTF setup (4H support-shelf breakdown or 1H SFP) on a 4H chart of BTC, ETH or SPX. Mark a major Monthly/Weekly S/R. Audit every instance of the setup in the 2 weeks before reaching the HTF level vs the 2 weeks after touching it. Document the win-rate shift and the average R.
**A-Ex2 Backtesting the Daily Open pivot at HTF levels.** Find 5 historical touches of a major Daily/Weekly S/R zone on ETH or SOL. On the 1H chart that day plot the 00:00 UTC Daily Open. Trace: at support, did price flush below the open first (lower wick) then reclaim to launch the green body? At resistance, push above first (upper wick) then drop below to launch the red body?
**B-Ex1 Origin shelf / breaker backside drill.** On a 1W or 1D chart of BTC/ETH/SOL mark a major historical range-high resistance where price wicked above and reversed. On 4H/1H at that top, box the last consolidation shelf before the push through; find the candle that broke down through that shelf; measure the R of entering on the underside retest with the stop above the spike high and the target at the opposing Daily support.
**B-Ex2 10-day Daily Open pivot + HTF structure live tracker (BTC or ETH).** Each session plot the 00:00 UTC Daily Open; check whether price is at a major Daily/Weekly S/R zone (if mid-range, log "No Trade — No HTF Context"); when at an HTF level, track whether price first moves against the expected direction across the open to set the wick, then crosses back to start the body expansion. [Tutor] Log line per day: date | HTF level or "none" | wick phase y/n | body phase y/n | notes. Observation only: no live trades required.
