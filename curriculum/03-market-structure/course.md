# Market structure course content
Source: "Market Structure, Structural Breaks (MSBs) & Continuation/Reversal Playbooks", based on the video "Technical Analysis Series - Market Structure" by CryptoCred. Credit the video once, at course start. Course text below follows the source closely (source timestamps removed). **[Tutor]** marks teaching aids added for this tutor, not source content.
**[Tutor] Shared definitions (sibling tutors cite these, not redefined there).** Swing high/low = 3-candle fractal (Lesson 1); HH/HL/LH/LL and MSB as taught in Lessons 1–2. Horizontal levels and S/R flips → Horizontal Support/Resistance Tutor. Candle closes and timeframe alignment → Time Frames Tutor. Order flow, stop hunts, liquidations → Market Microstructure Tutor. Stops, sizing, R-multiples beyond the R refresher below → Risk Management Tutor. This course uses those terms at the level the source does.
Historical note: the BTC $14k wick vs $12k body, the ETH/BTC weekly chart and the ETH/USD and SNX/USD chart walkthroughs are historical illustrations from the lecture. Say so when you use them; never present them as current prices or as advice.

**[Tutor] Teaching order:** 1.1 → 1.2 → 1.3 → 2.1 → 2.2 → (Fib and R refreshers before Lesson 3.1 rule 3 and Lesson 4 Setup 2) → 3.1 → 3.2 → 3.3 → 4 decision tree → Setup 1 → Setup 2 (4-tier spectrum, Fib pocket, R:R paradox) → Setup 3 → 5.1 → 5.2 → 5.3 → exercises. Lessons 2 and 4 are core: never skipped (see playbook).

# [Tutor] Chart basics primer (beginners only; one or two turns before Lesson 1)
```text
   |   <- upper wick: highest price traded (the high)
  ###
  ###  <- body: from open to close
  ###
   |   <- lower wick: lowest price traded (the low)
```
- A candle shows one period of trading: open, high, low and close (OHLC). The close is the last price when the period ends.
- Timeframe = how long each candle lasts (15-minute, 1-hour "1H", 4-hour "4H", Daily, Weekly). Higher timeframe (HTF) = longer candles; lower timeframe (LTF) = shorter.
- Check question: "A Daily candle opens at 100, trades up to 112, down to 97, closes at 108. Where's the high, the low and the close?" (**112, 97, 108**)
- Candle patterns in depth belong to the Candlestick Charts Tutor; this course only needs high, low, close, wick and body.

# Lesson 1: Defining Market Structure & Swing Anchor Selection
1.1 Core definitions & acronyms
Market Structure (MS) is the sequence of proximate highs and lows in a given financial instrument. Market structure is primarily a contextual tool rather than a standalone mechanical trading system, and its reliability scales directly with how obvious and unambiguous the structure appears to the broadest number of market participants.

| Acronym | Full term | Structural definition & role |
|---|---|---|
| MS / MSB | Market Structure / Market Structure Break | The prevailing sequence of highs and lows, and the specific event that violates and shifts that sequence |
| HH / HL | Higher High / Higher Low | Building blocks of bullish market structure |
| LH / LL | Lower High / Lower Low | Building blocks of bearish market structure |
| SH / SL | Swing High / Swing Low | The structural pivot anchors used to map market structure |

- Swing High (SH): a candlestick high flanked by a lower high on both sides (a high sandwiched between two lower highs).
- Swing Low (SL): a candlestick low flanked by a higher low on both sides (a low sandwiched between two higher lows).

1.2 The swing filtering problem (signal vs noise)
If you mark every 3-bar fractal swing high and swing low on a Daily chart, your screen becomes an unactionable forest of arrows with levels every 1%. On an intraday chart, raw unfiltered swings are pure noise. To isolate meaningful anchors, apply five quality filters:
1. **Recency:** proximate, recent swings carry far more weight for current positioning than ancient historical pivots.
2. **Magnitude of the subsequent move:** how large and impulsive was the displacement that followed the high or low? A swing that launched a massive multi-week expansion is structurally superior to a minor pivot inside chop.
3. **The visual "smell test" (low-hanging fruit):** choose the most obvious, outstanding highs and lows that jump off the chart at first glance without squinting.
4. **Confluence ("If in doubt, S/R it out"):** does the swing align with a multi-touch horizontal support/resistance level, a higher-timeframe open (Monthly/Weekly/Daily Open) or a clean trendline break? The more eyes anchored to a level, the more significant its break.
5. **Candle bodies vs wicks for mapping:** orthodox traders map wicks; anchoring to candle body closes on higher timeframes strips out anomalous scam-wicks (historical example: Bitcoin's isolated $14k wick vs the cleaner $12k body structure). Whichever you choose, keep strict internal consistency.

1.3 Market structure vs trend & the multi-structure reality
- Market structure ≠ trend. They're complementary, not identical. A moving average (like the 200-day MA) gives a binary read on trend (price is above or below it).
- Market structure is fractal and non-uniform: on the same Daily chart you can have an intact macro Higher Low alongside a shorter-term Lower Low, depending on how strictly you filter swings.
- How they complement each other: a lower-timeframe (LTF) bearish MSB inside a higher-timeframe (HTF) bull trend does not mean the macro bull market is over; it's the mechanism that pulls price down into a macro Higher Low buying opportunity.
- **Golden warning:** do not chase every MSB. If you treat every minor structural shift as a signal to market-buy or market-sell, you turn yourself into a glorified breakout/breakdown chaser.

**[Tutor] Worked example (swings from numbers):** candles 1–9, highs 105, 110, 108, 104, 107, 115, 112, 109, 118; lows 100, 104, 101, 98, 102, 108, 105, 103, 110. Swing highs: candle 2 (110) and candle 6 (115). Swing lows: candle 4 (98) and candle 8 (103). 115 > 110 = HH; 103 > 98 = HL → bullish structure; candle 9's high of 118 takes out the 115 SH. (Checked in Python.)

# Lesson 2: Identifying Market Structure Breaks (MSB)
2.1 CryptoCred's streamlined MSB definition vs orthodox dogma
An MSB is a violation of the prevailing sequence of highs and lows in the opposite direction:
- **Bullish MSB:** a sequence of Lower Highs is violated by price printing a Higher High. (When looking for a bullish shift, watch what price does at resistance/highs, not the lows.)
- **Bearish MSB:** a sequence of Higher Lows is violated by price printing a Lower Low. (When looking for a bearish shift, watch what price does at support/lows, not the highs.)
Why CryptoCred rejects the two "strict orthodox" rules (other schools add them; he discards them as overly restrictive and lagging):
- Orthodox critique 1, "You need a Higher Low BEFORE the Higher High": waiting for a HL + HH combination is overly conservative and late.
- Orthodox critique 2, "The broken Lower High MUST have preceded an absolute Lower Low": some purists say breaking a swing high only counts if that swing high was the origin of the absolute lowest low of the downtrend.
- Historical chart proof (ETH/BTC Weekly): price formed a major swing high, pulled back to a Higher Low (no new Lower Low), then broke decisively above that weekly swing high. Purists would disqualify that breakout because the prior leg down didn't make a lower low, and missed a massive macro bull run that CryptoCred and Technical Roundup captured via the simple Higher High rule.

2.2 The 3 confirmation variants & the same-timeframe close rule
When has a swing officially been broken?
- **Variant A (wick-to-wick):** swings drawn with wicks; a mere wick poke beyond counts as an MSB (prone to stop-hunt fakeouts).
- **Variant B (wick anchor + candle close, most popular):** swings drawn with wicks, but a full candle close beyond the wick confirms the MSB.
- **Variant C (body anchor + candle close, CryptoCred's preference):** swings drawn with candle body closes, and a candle body close beyond that level confirms the MSB.
- **Same-timeframe close rule:** always require a close on the same timeframe used to map the anchor. If you mark a Daily swing high, a 1-hour candle closing above it is not a Daily MSB; wait for a Daily close above the Daily high.

**[Tutor] Worked example (MSB from numbers):** highs 130, 124, 126, 118, 121, 112, 117, 123, 128; lows 122, 116, 119, 110, 114, 104, 108, 115, 120. Swing highs 126 (c3) → 121 (c5) = LH; swing lows 116 → 110 → 104 = LLs: bearish. Candle 8 wicks to 123 but closes 120 (Variant A would call an MSB; B would not). Candle 9 closes 126 above the 121 LH → Bullish MSB under Variant B. The origin swing low that launched it is 104. (Checked in Python.)

# Lesson 3: The 4 Non-Execution Uses of an MSB
An MSB does not always require opening a new trade; it's an analytical multi-tool with four high-value applications. **[Tutor]** The source teaches them in sections 3.1–3.3; this course counts them as: (1) setting directional bias, (2) the defensive rules for anyone trading counter-trend against it, (3) auditing a level's CV to filter S/R, and (4) LTF MSBs as confirmation at HTF levels (with four dangers and a middle ground).

3.1 Directional bias & counter-trend rules
- After a Bullish MSB (HH): buyers are in control; anticipate higher prices (with or without a pullback to a HL) and default to long setups. If you're short, an MSB is a signal to flatten, hedge or trail stops.
- After a Bearish MSB (LL): sellers are in control; anticipate lower prices (with or without a bounce to a LH) and default to short setups.
The 5 defensive rules for trading counter-trend (against an MSB):
1. **Shorter holding periods:** get in and get out.
2. **Conservative targets:** take full profit at the First Trouble Area (FTA) rather than swinging for home runs.
3. **Higher minimum R-multiple via tighter invalidation:** if your trend-following minimum is 1.5R, require at least 2.0R+ counter-trend to compensate for the lower strike rate. Crucial nuance: achieve the higher R by demanding closer invalidation (a tighter stop), never by stretching the target into unrealistic territory.
4. **Aggressive "evolving R" management:** don't "let winners run"; babysit the position and protect unrealised P&L.
5. **Reduced position sizing:** bet smaller against the dominant structural flow.
(Conversely, trading with the MSB: longer holding periods, more liberal targets, hands-off management, larger sizing.)
**[Tutor] R example (hypothetical, checked in Python):** counter-trend long, FTA at 150. Entry 140, stop 130 → 10 ÷ 10 = 1R: too low. Right fix: find an entry with closer invalidation, e.g. entry 140, stop 135 → 10 ÷ 5 = 2R at the same FTA. Wrong fix: keep the 130 stop and move the target to 160 (also 2R on paper) when 160 sits beyond the FTA.

3.2 Filtering good S/R levels ("asking a level for its CV")
If your chart has too many horizontal levels and you don't know which will hold or get sliced through, use market structure to audit each level's CV (list of achievements) by working backwards from an MSB. (Diagram redrawn from the source's sketch.)
```text
STRONG SUPPORT (impressive CV)     WEAK SUPPORT (mediocre CV)

 old SH ...........  /\ <- HH       old SH ..........
          /\        /                   /\    /\ <- only a LH
         /  \      /                   /  \  /  \  (no MSB)
        /    \    /                   /    \/    \
              \  /                         ^
               \/                       [WEAK SL]
               ^
          [ORIGIN SL]  forced a Higher High = elite support
```
- **Strong support rule:** a swing low whose bounce forced a Bullish MSB (a HH) is proven, institutional-grade support. Compare two adjacent lows: if Low A bounced and only made a LH, its CV is weak; if Low B launched the rally that broke structure into a HH, Low B is the true structural anchor.
- **Strong resistance rule:** a swing high whose sell-off forced a Bearish MSB (a LL) is proven, elite resistance.

3.3 LTF MSBs as entry triggers (and the "confirmation" trap)
How do you know if a HTF level will hold? You don't. Multi-timeframe traders shift the odds by waiting for an LTF MSB inside the HTF level before entering:
- Bullish: price drops into Daily support → drop to the 1H/4H → wait for an LTF Higher High (bullish MSB) at the level to prove buyers are stepping in.
- Bearish: price rallies into Daily resistance → wait for an hourly bearish MSB (LL) to prove sellers are defending.
**The 4 dangers of obsessing over LTF confirmation** (it works for veteran systematic traders such as TraderSZ, but developing traders often become their own worst enemies):
1. **Paralysis & over-trading at the level:** plan a great Daily trade, get scared on arrival, zoom into the 5-minute chart, get chopped up opening and closing 20 times on random market orders, and watch the original plan play out without you.
2. **Entry price vs confirmation trade-off:** great confirmation and a worse price, or no confirmation and a prime price; you rarely get both.
3. **Locked out of V-reversals:** requiring LTF build-up systematically misses fast V-bottoms and wick sweeps.
4. **Habit of chasing green/red candles:** you only feel comfortable buying after price has already rallied well away from support.
**CryptoCred's middle ground:** instead of noisy 5-minute charts, use Daily market structure at Weekly levels (so you don't wait 14–21 days for multi-week candles to close), or use Daily structure to navigate price discovery when an asset (e.g. Bitcoin above all-time highs) has no overhead horizontal levels left.

# Lesson 4: The Master Execution Playbook — The 3 Market Structure Setups
Once a valid MSB has closed, all reactive execution falls into a 3-setup decision tree: two continuation setups with the MSB and one reversal setup trading the MSB's failure.
```text
          [MSB CONFIRMED]  (e.g. Bullish MSB = Higher High close)
                 |
     +-----------+------------------+
     |                              |
 Holds the breakout            Slices below the breakout
 flip level?  YES              level? YES
     v                              v
 SETUP 1: IMPULSE              Holds above the prior swing low
 CONTINUATION                  (look in the 0.618-0.786 Fib)?
 (minimal pullback / S/R flip)      |
 - trade AT the MSB level      +----+--------------------+
 - high aggression, shallow    YES                       NO (makes a Lower Low)
                               v                         v
                        SETUP 2: RETRACEMENT       SETUP 3: MSB REVERSAL
                        CONTINUATION (HL/LH)       (failed continuation trap)
                        - trade FOLLOWING the MSB  - bulls trapped offside
                        - deeper 0.618-0.786 +     - flip bias, trade the
                          S/R zone                   retest the opposite way
```
Setup 1: Continuation from the MSB level (minimal pullback / S/R flip)
- Core premise: trade AT the exact horizontal level whose break caused the MSB, anticipating immediate continuation after a shallow retest.
- Bullish: price breaks a swing high to print a HH; long on the pullback retest of that broken swing high (resistance → support flip). Bearish: price breaks a swing low to print a LL; short on the retest of that broken swing low (support → resistance flip).
- **Wick vs body trade-off:** a limit order at the wick extreme sits closer to market price: higher chance of a fill, worse entry. At the body it sits deeper inside the structure: better entry and tighter risk, higher chance of missing the fill.
- Invalidation: the S/R flip fails (price closes decisively back through the broken MSB level).

Setup 2: Continuation from the pullback level (meaningful retracement: fishing for the HL or LH)
- Core premise: trade FOLLOWING an MSB when Setup 1 fails to hold, fishing for the deeper HL (bullish) or LH (bearish).
- The mistake that used to wreck CryptoCred: early on he traded pure horizontal levels without structure context. When price made a HH then closed back below the breakout high, he assumed a bearish failed breakout / S/R flip failure and shorted aggressively. Again and again the short drifted into mid-range, stalled and reversed violently upward to stop him out.
- The realisation: bullish structure needs HHs AND HLs, and nowhere is it written that the HL must form right on the shallow breakout level. Dropping back below the breakout high does NOT invalidate a bullish MSB while the pullback stays above the prior swing low and forms a HL. Breakout buyers at the top get flushed (brief short-term bearishness), but the structure stays bullish all the way down until the prior swing low is violated.
- **The 4-tier spectrum of post-MSB behaviour (bullish example):**
  1. Ultra-bullish: HH → immediate vertical move, zero pullback.
  2. Bullish (Setup 1): HH → shallow retest of the breakout high → continuation.
  3. Still bullish (Setup 2): HH → drops back below the breakout high → HL deeper in the leg → continuation.
  4. Bearish / invalidated (Setup 3): HH → drops below the breakout high AND breaks the prior swing low to print a LL.
- **Pinpointing the pullback zone (the 0.618–0.786 Fib pocket):** the space between the broken MSB level and the prior swing low/high is often huge on HTFs. Anchor a Fibonacci retracement from the origin swing low to the new HH (or origin swing high to the new LL), then look inside the 0.618–0.786 pocket ("golden pocket"/OTE) for an overlapping horizontal S/R, supply/demand base or HTF open.
- **The R:R vs probability paradox near invalidation:** the deeper price drops toward the invalidation swing low, the tighter the stop and the higher the theoretical R:R. The trap: if your best HL candidate (say a demand box + 0.618–0.786 cluster halfway down the leg) is smashed and closed below, and price hovers just above the final swing low, don't blindly buy because the R:R is huge. Once the best structural bounce candidate fails, the probability of the trade working has collapsed.
- Lecture walkthroughs (historical): five Daily BTC/USD and altcoin charts where price broke structure, sliced through the shallow S/R flip with no reaction, retraced into the 0.618–0.786 pocket + supply/demand block, and launched into full trend continuation.
**[Tutor] Fib pocket examples (checked in Python):** origin SL 100 → HH 200: 0.618 = 138.2, 0.786 = 121.4 (pocket 121.4–138.2). Origin SH 200 → LL 100: 0.618 = 161.8, 0.786 = 178.6. Lesson 2 example: origin 104 → HH 128: 0.618 ≈ 113.17, 0.786 ≈ 109.14.
**[Tutor] Full life cycle in numbers (hypothetical, checked in Python):** swings H200, L170, H190 (LH), L160 (LL), H180 (LH), L150 (LL), then a close at 185 above 180 = bullish MSB; origin SL 150.
- Setup 1: price retests 180 and holds → long idea at the 180 flip; invalidation: a decisive close back below 180.
- Setup 2: price closes back below 180 but stays above 150 → still bullish; look for a HL in the 157.49–163.37 pocket (0.786–0.618) with S/R confluence.
- Setup 3: price closes below 150 → LL; the MSB failed, bias flips bearish; the broken 150 becomes the retest level.
**[Tutor] Paradox in numbers (hypothetical):** origin SL 100 → HH 200, stop 98, target retest of 200. Entry 138 → 1.55R; entry 121.4 → ≈3.36R; entry 102 → 24.5R. The 24.5R entry only exists after the pocket has failed, so its probability is far worse.

Setup 3: The MSB reversal (failed continuation squeeze)
- Core premise: trade in the OPPOSITE direction of a recent MSB after both Setup 1 and Setup 2 fail completely.
- **Bearish reversal (bullish MSB → LL):** price prints a HH. Breakout buyers pile in at the top; Setup 1 traders buy the S/R flip retest; Setup 2 traders buy the 0.618–0.786 dip expecting a HL. Instead price breaks below the origin swing low that launched the HH, printing a LL.
- **Why the move is explosive:** that origin swing low had an elite CV (it forced a HH, so it should have been rock-solid support). When it fails, every breakout buyer, S/R flip buyer and dip buyer of the whole bullish cycle is trapped underwater at once. Their stop-outs and capitulation (longs closing = market sells) fuel a violent cascade down.
- **Bullish reversal (bearish MSB → HH):** price prints a LL, luring in breakdown sellers, S/R flip shorts and LH retracement shorts. Price then rallies above the origin swing high that forced the LL. All bears are invalidated at once; their short-covering buy stops fuel a short squeeze, turning the broken origin swing high into high-conviction support.
- **How Setup 3 differs from Setup 1:** the entry looks just like a standard S/R flip (retest of the broken origin high/low), except it's preceded by a failed MSB in the opposite direction that trapped a whole cohort offside.
- Lecture walkthroughs (historical):
  1. ETH/USD 4H (bullish reversal): a clear swing high forces a LL (bearish MSB); shorts pile in; price smashes back above that origin swing high, flips the resistance box into support on the retest, and squeezes vertically.
  2. ETH/USD Daily (bearish reversal): a major consolidation low launches a HH; on the pullback both the shallow flip and the deeper HL retracement fail, and price closes below the origin low, trapping bulls and turning the broken floor into a prime short retest.
  3. SNX/USD (capitulation bottom reversal): price breaks macro support into a LL; tracing back to the origin upswing high (a box), price immediately reclaims it, trapping breakdown bears at the capitulation low and flipping the box into macro support.

# Lesson 5: Advanced Operational Nuances (Timeframes, Ranges & Early Warnings)
5.1 Timeframe precedence & proportional expectations
- Calibrate target expectations and holding time to the timeframe of the MSB: don't expect the world to end because a 15-minute chart printed a LL, and don't expect a Weekly MSB to fizzle out after 48 hours.
- An LTF MSB never cancels a dominant HTF trend on its own. For a Daily chart to pull back and print a bullish HL, the 15-minute and 1-hour charts MUST break structure bearishly first. Don't step in front of an HTF freight train by shorting every 15-minute red candle in a macro bull run; use the LTF bearish structure to time where the HTF dip finishes.
5.2 Market structure inside trading ranges
- Market structure is a trending/directional tool and degrades badly inside low-volatility sideways ranges. Mid-range, price constantly prints meaningless local HHs and LLs that don't follow through ("chop is chop").
- **Range extremity rule:** ignore MSBs in the middle of a range. Only act on MSBs at the extremities: a bearish MSB at the range high (resistance) or a bullish MSB at the range low (support).
5.3 Early warning: "failure to continue" vs full MSB
Waiting for a full HTF MSB before adjusting risk can be too late (blow-off reversals). Spot early cracks first:
- **Bullish slowdown (uptrend):** a clean HH → HL → HH trend fails to make a new HH on the next push, printing an equal or lower high, without yet breaking the prior HL. Not officially bearish (no LL), but less bullish: momentum exhaustion; tighten stops or scale down size.
- **Bearish slowdown (downtrend):** a clean LH → LL → LH trend fails to make a new LL, printing an equal or higher low. Not officially bullish (no HH), but sellers can no longer press to new lows: a potential reversal goes on your radar.

# Practical exercises
**Exercise 1: "Filtered vs unfiltered" swing mapping drill**
1. Open a Daily chart of an asset you don't normally trade (zero narrative bias).
2. Mark every literal 3-candle swing high and low over a 6-month window to see the raw noise.
3. Wipe the chart and, in under 60 seconds, mark only the 4–6 most obvious swing highs and lows that launched major expansions or aligned with key S/R ("the less you think about it, the better the results").
**Exercise 2: Mapping the 3-setup decision tree on historical charts**
Find and screenshot one historical example each of Setups 1, 2 and 3 on a Daily or 4H crypto chart:
- Chart 1 (Setup 1): mark the MSB level (step 1), the candle close that broke it (step 2), and the shallow S/R flip retest entry (step 3).
- Chart 2 (Setup 2): an MSB where price sliced back through the breakout level without holding; draw the Fib from the origin swing to the new extreme and highlight the HL/LH bounce inside the 0.618–0.786 + S/R confluence zone.
- Chart 3 (Setup 3): a failed MSB where price broke below the origin swing low that forced a HH (or above the origin swing high that forced a LL); mark the resulting squeeze retest.

# [Tutor] Fibonacci retracement refresher (teach before Setup 2)
A Fib retracement measures how far price has pulled back of a completed swing. Level price (bullish leg) = high − (high − low) × ratio; (bearish leg) = low + (high − low) × ratio. 0.618 = 61.8% of the leg given back; 0.786 = 78.6%. Deeper ratio = closer to the origin swing (the invalidation). Example: 100 → 200: 0.5 = 150, 0.618 = 138.2, 0.786 = 121.4. Always anchor origin swing → new extreme, never the other way round.

# [Tutor] R-multiple refresher (teach before Lesson 3.1 rule 3)
1R = the distance from entry to stop (your initial risk). R-multiple of a target = (target − entry) ÷ (entry − stop) for a long (mirror for a short). Example: entry 140, stop 130, target 160 → 20 ÷ 10 = 2R. Closer stop → higher R for the same target. Position sizing and risk per trade belong to the Risk Management Tutor.

# [Tutor] Glossary (define on first use)
- Market structure (MS): sequence of proximate highs and lows. MSB: violation of that sequence in the opposite direction.
- Swing high/low (SH/SL): high flanked by lower highs / low flanked by higher lows. 3-bar fractal: the raw one-candle-either-side version.
- HH, HL, LH, LL: higher high, higher low, lower high, lower low.
- Origin swing: the swing low (high) that launched the move which made the HH (LL).
- Bias: default direction for setups. Counter-trend: trading against the latest MSB.
- S/R flip: broken resistance acting as support (or the reverse) on a retest.
- Wick / body: the thin line showing the extreme / the open-to-close block. Candle close: the final price of a candle on its own timeframe.
- HTF / LTF: higher / lower timeframe. HTF open: the Monthly, Weekly or Daily opening price.
- FTA (First Trouble Area): the first nearby level likely to block price.
- R / R-multiple, R:R: reward measured in units of initial risk. Evolving R: actively protecting open profit.
- Invalidation: the price that proves the idea wrong (where the stop goes).
- Fib pocket / golden pocket / OTE: the 0.618–0.786 retracement zone.
- Supply/demand base: a consolidation block where a strong move started.
- Range, range extremities: sideways market and its high/low boundaries. Chop: directionless mid-range movement.
- Failure to continue: a trend missing its next HH (or LL) without yet breaking structure.
- Trapped / offside: holding a position the market has moved against; their forced exits are market orders.
