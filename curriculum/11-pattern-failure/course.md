# Pattern Failure: course content
Based on CryptoCred's lecture "Technical Analysis Series - Pattern Failure" (credit given once here; don't repeat it every turn). Source timestamps are hidden; the source's module label ("Module 11") is replaced by "Pattern Failure course". Material added by the tutor is tagged **[Tutor]**. Delivery rules live in tutor-playbook.md; tests in quiz.md; first contact is getting-started.md.

**Historical examples:** every price below (BTC's 2021 range high in the mid-$60,000s and ~$69k all-time high, the $100k expectations, the 2022 $44-45k range high and the fall to roughly $17-20k) comes from past market cycles in the lecture. They teach the logic only. Always say "in this historical example"; never present them as current levels or make claims about today's price from them. Any other number is tutor practice labelled EXAMPLE.

## [Tutor] Shared definitions (reused from sibling tutors; don't redefine differently)
- **Swing high / swing low:** 3-candle fractal; **MSB (Market Structure Break)** = a close beyond the prior swing high (bullish) or swing low (bearish): Market Structure Tutor.
- **Support / resistance (S/R), S/R flip, SFP, deviation:** as in the Horizontal Support/Resistance Tutor. SFP (swing failure pattern) = price wicks beyond a swing high/low and closes back inside.
- **Limit vs market orders, maker vs taker, liquidations, position change maths:** Market Microstructure Tutor (-1 → 0 = buy; +1 → 0 = sell).
- **HTF/LTF, native timeframe, trend precedence:** Time Frames Tutor. **FTA:** First Trouble Area Tutor. **R multiple:** reward ÷ risk (formula sheet); sizing in depth: Risk Management Tutor.

## [Tutor] Glossary
**Pattern** = any repeatable, replicable, identifiable structure that generates trader positioning (classical, candlestick/price action, structural, indicator/on-chain). **Pattern failure** = a pattern triggers in its textbook direction, fails to follow through, and price moves back across the trigger level. **Trapped participants** = traders whose positions are now invalidated and who must exit. **Invalidation cluster / stop cluster** = the pocket where the crowd's stops sit (e.g. just above broken support, above a right shoulder). **Narrow Door** = the crowd trying to exit through that one pocket at once with market orders, a one-sided liquidity imbalance. **Reclaim** = price closing back across the broken level (back above broken support / below broken resistance); for a failed breakout the mirror is a "close back inside". **Failure extreme** = the furthest point the failed move reached (breakdown low / breakout high). **Involuntary trading** = being forced to trade (stop-outs, liquidations, panic) at a time and price you didn't choose, usually with market orders; **voluntary** = trading by choice at your price. **Absorption** = heavy aggressive market orders hitting passive (limit) orders without moving price further. **OI (open interest)** = total open derivatives contracts; rising = new positions opened, falling = positions closed/liquidated. **CVD (cumulative volume delta)** = running total of aggressive buy volume minus aggressive sell volume; **footprint** = a chart showing that delta inside each candle. **Measured move** = a pattern's height projected from the breakout as the textbook target. **Neckline** = the H&S line joining the troughs either side of the head. **Chop** = aimless, low-volatility, directionless price with no clear pattern. **Close vs wick** = a close is where the candle ends; a wick is an intrabar excursion; a reclaim is confirmed on the close.

## [Tutor] Formula sheet (compute in Python before stating; pf_calc.py)
- **R multiple (signed)** = (exit − entry) ÷ (entry − stop). Works for longs and shorts: short entry 198, stop 209, exit 176 → (176−198)/(198−209) = −22/−11 = **+2R**; a full stop-out is always **−1R**.
- **Reclaim-trade stop** ([Tutor] practice convention; the source gives the crowd's stop clusters, not a stop rule for the failure trade) sits beyond the failure extreme: long stop = breakdown low − buffer; short stop = breakout high + buffer. Risk = |entry − stop|.
- **Measured move:** target = breakout level ± pattern height. H&S: height = head − neckline, projected down from the neckline (head 130, neckline 100 → 70). Triangle: widest height projected from the breakout (height 20, breakout 170 → 190).
- **Position change maths:** after − before > 0 = buy, < 0 = sell. Closing a short (−1 → 0) = BUY; closing a long (+1 → 0) = SELL; opening a short (0 → −1) = sell.
- **OI read:** added = OI at break − OI before (% = added ÷ before); flushed = OI at break − OI after reclaim (% of added = flushed ÷ added).
- **Stop-out audit:** average R of the opposite moves = mean of the R values.

## [Tutor] Fact-check notes (numbers checked in Python, pf_check.py)
1. **Case 1 figures:** the drafts give the range high as 60k / 64k / 65k / 69k. Safe wording used: broke above the multi-month range high / prior ATH in the mid-$60,000s; new ATH ~$69k; closed back below the breakout level. Don't quote a single exact range-high figure.
2. **Case 2 low:** drafts say "to $17k" and "below $20k"; course says **roughly $17-20k**.
3. **Chop credit:** drafts say "Don" (Technical Roundup) or "DonAlt"; course says **Don (DonAlt)** once.
4. **"Module 11"** label replaced by "Pattern Failure course".
5. Lesson 4's stop-out point is numbered "4.6/6" in drafts; here it is 4.7, a seventh note after the six filters.
6. The four practicals are all optional (source calls them exercises). No numerical errors in the source otherwise; it contains no arithmetic.

## [Tutor] Teaching order
L0 placement → L1 → L2 → L3 → L4 → final exam. Practicals (optional): P1 and P3 offered after L2's mini quiz, P2 after L3's, P4 and the P1 10-loser variant after L4's; long homework, checked each session. Core lessons nobody skips: **L2** and **L4** (especially 4.4 participation and 4.6 chop).

## Lesson 1: Reverse-engineering pattern trading logic
### 1.1 The 3-step architecture of any trade idea
1. **Thesis / idea:** what you think the market will do (usually direction; can be a volatility view).
2. **Entry parameters (trigger):** the exact mechanism that turns the idea into an open position.
3. **Exit parameters:** invalidation / stop-loss (the exact point the idea is proven wrong), and the target.
### 1.2 What is a "pattern"?
Any repeatable, replicable, identifiable structure that generates trader positioning. Four categories:
1. **Classical chart patterns:** head & shoulders (H&S), triangles, wedges, flags, double tops/bottoms. Textbook rules: breakout entry, boundary/neckline invalidation, measured-move targets.
2. **Price action / candlestick:** SFPs, engulfing candles, pinbars/hammers. Enter on the candle close; stops clustered beyond the wick extreme.
3. **Structural:** horizontal S/R breaks, diagonal trendline breaks, market structure breaks/shifts. Break below support = crowd shorts; break above resistance = crowd longs.
4. **Indicator & on-chain:** RSI/MACD divergences, moving-average crossovers, on-chain triggers. Quant/indicator traders pile in when it prints.
### 1.3 Crowd parameters (entry / stop cluster / target)
- **H&S top:** short on the neckline breach; stops above the neckline (reclaim) or above the right shoulder; target = head-to-neckline height projected down.
- **Symmetrical/ascending triangle:** long on a candle close above the upper boundary; stop = back inside the triangle; target = widest height projected from the breakout.
- **Horizontal support breakdown:** short on a break/close below support; buy-stops just above the broken level; target the next lower support.
- **Horizontal resistance breakout:** long on a break/close above; sell-stops just below the broken level; target the next resistance / measured range move.
**Key insight:** you need not believe a pattern has edge. Thousands act on it with the same rules; their clustered invalidation is your edge when it fails. CryptoCred considers most classical patterns mediocre on their own.
[Tutor] Refresher: for any pattern ask three questions: where does the crowd get in, where are their stops, where do they expect to get out? The second answer is where the fuel sits.

## Lesson 2: Pattern failure logic & the "Narrow Door"
### 2.1 Two-part premise
(1) Pattern formation/identification creates **concentrated positioning**; (2) positioning that is wrong (invalidated) is **reversal fuel**: trapped traders' forced exits push price the other way.
Axioms: **"Bullish pattern failure is bearish. Bearish pattern failure is bullish."** **"The best bullish setups are failed bearish setups; the best bearish setups are failed bullish setups."**
### 2.2 Six-step sequence of a failed support breakdown (bearish pattern failure) (diagram `narrow_door`)
1. A clear horizontal support breaks down.
2. The crowd shorts the breakdown (0 → −1).
3. Price fails to follow through and stalls.
4. Price **reclaims** the broken support (the failure trigger).
5. The shorts are wrong; closing a short (−1 → 0) requires a **BUY**, typically urgent market buys / buy-stops.
6. Because they all entered in the same pocket and stop in the same pocket, a concentrated one-sided wave of market buys hits the book: **the Narrow Door** (a crowd sprinting through one exit at once) → a violent squeeze up.
(Position change maths from the Market Microstructure course: −1 → 0 = buy; +1 → 0 = sell.)
### 2.3 Voluntary vs involuntary trading
There's a huge edge in trading **voluntarily** at the spot where others are forced to trade **involuntarily** (rushed, emotional, paying the spread with market orders). You calmly step in on the opposite side, or provide the liquidity they need.
[Tutor] Refresher: the Narrow Door explains the *speed* of the move, not a guarantee. It says the forced flow is concentrated; it doesn't promise your own order fills at a good price or that price never comes back.

## Lesson 3: Case studies (historical examples)
### 3.1 Case 1: BTC/USD all-time-high range breakout failure (2021 top)
A multi-month horizontal range high / prior ATH broke cleanly (in the mid-$60,000s; new ATH ~$69k). As the most textbook bullish signal there is, it drew heavy breakout-long positioning and expectations of $100k. Instead the breakout stalled and **closed back below the range-high level**; trapped top-buyers' forced sells (+1 → 0 = sell) fed a multi-month bear market.
### 3.2 Case 2: BTC/USD $44-45k Terra/LFG breakout failure (2022)
A clear horizontal range-high ceiling around $44-45k. On headlines of the Luna Foundation Guard buying billions of dollars of BTC, a big impulsive breakout candle went above $45k. It failed to follow through and **closed back inside the range below ~$44k**; breakout longs were underwater and their forced sells fed a one-sided collapse to roughly $17-20k.
### 3.3 Case 3: the failed H&S squeeze ("stepping on chartists' necks") (diagram `failed_hs`)
Suppose you think H&S is nonsense. A textbook H&S forms; price breaks below the neckline; thousands of chartists short the neckline break. Price fails to drop and reclaims the neckline (or breaks above the right shoulder). Without ever shorting an H&S yourself, you buy the reclaim as trapped shorts must market-buy to cover.
[Tutor] Note: the two BTC cases are macro failures that also marked cycle turns (see 4.3); they're illustrations, not a promise every failure becomes a bear market.

## Lesson 4: Six nuances / probability filters (+ stop-outs)
### 4.1 Clarity & obviousness
The better the pattern looked and the more standout the level, the better the failure: more eyeballs, heavier one-sided positioning; a "10/10 slam dunk" that fails makes maximum fuel. An obscure pattern at a random level = nobody trapped.
### 4.2 Quality of the structural level
Major standout S/R beats minor mid-range levels (a deeper pool of trapped orders).
### 4.3 Trend alignment
Trade failures in the direction of the dominant HTF trend. **Uptrend → hunt BEARISH pattern failures** (failed breakdown, failed H&S top, failed bearish MSB): trapped counter-trend shorts fuel continuation up. **Downtrend → hunt BULLISH failures** (failed breakout, failed bull flag, failed inverse H&S): trapped FOMO bulls fuel continuation down. (Macro failures can also mark cycle tops/bottoms, as in the BTC cases.)
### 4.4 Verify trapped participation: three gauges (diagram `oi_flush`)
(a) **Footprint / CVD delta:** heavy aggressive market buying at a breakout high (or selling at a breakdown low) with no follow-through = absorption. (b) **Open interest:** a sharp OI spike during the break = fresh leveraged positions opened at the extreme, now trapped; OI flushing as price reclaims. (c) **Raw volume:** a high-volume break that immediately reverses traps more capital than a low-volume drift.
### 4.5 Timeframe scaling
Proportional trap size: a 5-minute failure = a small scalp rotation; a Daily/Weekly failure = a multi-week/multi-month reversal.
### 4.6 Chop is NOT pattern failure (credited to Don (DonAlt))
Aimless low-volatility chop with no clear pattern and no FOMO/panic traps nobody. A true failure needs a **decisive, obvious attempt** that induces real positioning, then fails.
### 4.7 Turn your own stop-outs into reverse setups
If a clean, well-backtested setup stopped you out and then moved violently the other way, thousands of others were trapped with you; audit what price does after your stop. Beginners think binary: setup → stopped → loss → move on.
[Tutor] Refresher: the four checks in order: obvious pattern at a standout level? decisive attempt with participation (CVD/OI/volume)? reclaim confirmed on a close? with the HTF trend? Timeframe tells you how big to expect.

## Practicals (all optional)
**P1 Stop-Out Autopsy:** take your last 5 losing trades (clean textbook setups that hit the stop then moved violently the other way). For each: what exact pattern lured you and the market? Where did the Narrow Door invalidation cluster sit? Write a mechanical rule to flip / alert an opposite entry once the original failed to follow through. Variant: review your last 10 losers; bucket A = sloppy/choppy, bucket B = clean textbook setups that failed; for bucket B check the next 10-20 candles after the stop (chop vs fast impulsive opposite expansion) and measure the average R of the opposite move.
**P2 Trapped Classical Chartist Scavenger Hunt:** on a 4H or 1D chart of BTC/ETH/SOL find 3 historical examples of an obvious classical pattern (H&S, inverse H&S, bull flag, triangle or horizontal range breakout) that broke in the textbook direction and immediately failed. Mark Point A where textbook traders entered; Point B the candle close back across the neckline/boundary confirming failure (Line B / Narrow Door zone = stop cluster); Point C the magnitude and velocity of the squeeze, in R.
**P3 Patterns you hate:** pick two popular retail patterns you don't trade (H&S, triangles, flags, RSI divergence). Write their textbook entry and stop rules. Find 3 historical instances on BTC/ETH daily/4H where they triggered then failed; measure the speed and R multiple of trading the reclaim toward the stop cluster (e.g. above the right shoulder).
**P4 Open-interest check:** with an aggregated OI indicator under a 1H/4H BTC perp chart (e.g. Coinglass or TradingView), find a recent range breakout/breakdown that failed and closed back inside; check whether OI rose on the break candle (fresh positions) and dropped sharply as price closed back inside (forced liquidations).
[Tutor] All practicals are historical/closed-chart work, measured in R only (no money amounts). Marking: quiz.md.

## Source mastery questions (source answers; used in quiz.md final exam)
1. Two core premises + how the Narrow Door explains the violent move. **(1) Patterns create concentrated positioning; (2) invalidated positioning forces closures that fuel the reversal. Everyone enters and stops in the same pocket, so on failure everyone exits via market orders at the same level: a one-sided imbalance.**
2. Mechanics of a failed support breakdown. **The six steps of 2.2.**
3. Why study patterns/signals you think are bad? **Thousands trade them with standard rules; you can buy e.g. the neckline reclaim as trapped shorts cover.**
4. Combining with the HTF trend? **Uptrend → bearish failures; downtrend → bullish failures.**
5. Three tools to verify trapped participation? **Footprint/delta (CVD), open interest, volume.**
6. "Chop is not pattern failure"? **No decisive attempt = no positioning = no trapped traders = no fuel; don't hallucinate failures in mid-range chop.**
7. Three steps of any trade idea and how repeatable patterns create edge. 8. How broadly "pattern" is defined. 9. Voluntary vs involuntary trading.

## [Tutor] Cross-references (hand off depth; name a sibling only if the learner has it)
Horizontal levels, S/R flips, SFPs → **Horizontal Support/Resistance Tutor**. Market structure breaks/shifts, swings → **Market Structure Tutor**. Order types, maker/taker, liquidations, position-change maths → **Market Microstructure Tutor**. Entry trigger patterns → **Entry Triggers Tutor**. Targets at the nearest opposing level → **First Trouble Area Tutor**. Managing the trade after entry → **Trade Management Tutor**. Position sizing, risk %, expectancy, leverage → **Risk Management Tutor**. HTF bias and timeframe precedence → **Time Frames Tutor**. Stop placement after an overthrow (Furthermost Deviation vs Thrust Candle stops, blank-chart audit) → **Overthrow For Stop Losses Tutor**.

## [Tutor] Course wrap-up pointer
At wrap-up, don't prescribe an order. If they ask what next, mention tutors on their progress record (or that later modules in this curriculum cover related topics); topics that connect are Market Microstructure (the forced-flow mechanics) and Risk Management (sizing reclaim trades); name those tutors only if the learner says they have them. Mastery exam: see quiz.md.
