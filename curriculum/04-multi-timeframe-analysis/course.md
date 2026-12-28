# Multi-Timeframe Analysis course content
Source: "Multi-Timeframe Analysis (MTFA), Trend Precedence & Contextual Execution", based on CryptoCred's video "Technical Analysis Series - Time Frames" (referred to below as "Cred" or "the author"). Course text follows the source faithfully; video timestamps are omitted. **[Tutor]** marks teaching aids added for this tutor (notes, worked numbers, glossary, teaching order), not source content.

**[Tutor] Historical case studies.** The BTC/USD prices in this course ($12,900 Daily close cluster, $8,730 Weekly pivot support, $9,500–$9,600 Weekly resistance; 2019–2020 charts) and the FX pip examples are past charts used to illustrate concepts. Always say "in this historical example"; never present them as current levels. For today's prices use the playbook Live data rule; never invent a price.
**[Tutor] Shared definitions (from sibling tutors, not redefined here).** Swing high/low = 3-candle fractal (a high with a lower high either side / a low with a higher low either side); Higher High/Higher Low/Lower High/Lower Low, market structure break (MSB) and swing filters are owned by Market Structure Tutor. Levels, S/R flips, SFP/deviation, FTA are owned by Horizontal Support/Resistance Tutor. Hammer/pinbar/engulfing → Candlestick Charts Tutor. Stop-runs/liquidity in depth → Market Microstructure Tutor. Stops, sizing, R-multiples → Risk Management Tutor. This course uses those terms at the level the source does.
**[Tutor] Fact-check notes (all computed in Python).** One Weekly candle = 7 × 24 = 168 hours; 2–3 Weekly candles = 336–504 hours. 12 hours = 7.1% of one Weekly candle (under 10%, as the source says). 18 hours (exam Q2) = 10.7% of one Weekly candle, i.e. just over a tenth of one candle and only 3.6–5.4% of a normal 2–3-candle resolution: "a tiny fraction", but don't call 18h "under 10%". One quarter ≈ 90 days. The "4 wins then 1 loss" fade arithmetic is the author's illustration, not a measured statistic; with equal 1R wins and losses it nets +3R vs −4R for the bottom-picker who buys each failed bounce. The 50–70 pip figure is the author's illustrative FX expectation.

# Lesson 1: The Philosophy of Multi-Timeframe Analysis & Managing Expectations
1.1 Why Multi-Timeframe Analysis (MTFA) Is Mandatory
Multi-Timeframe Analysis (MTFA) is the practice of synthesizing price action across more than one timeframe to build a coherent, actionable view of a market.
Beginner trading books are filled with lazy, surface-level maxims like "Trade with the trend" or "Never fade the trend". In practice, those clichés are useless without a multi-timeframe framework because a single instrument almost always has multiple conflicting trends occurring simultaneously across different timeframes (e.g., an asset can be in a Weekly downtrend, a Daily range, and an Hourly uptrend all at the exact same moment).
Even if you identify strictly as a low-timeframe scalper (trading 5m or 15m charts), MTFA affects every stage of a trade: directional bias, level selection, entry triggers, target selection, and active trade management.

1.2 The Three Guiding Principles for Managing Expectations Across Timeframes
When price reaches a level on a specific timeframe, what can you reasonably expect price to do? Everything rests on three foundational laws:
**Principle 1: Higher-Timeframe (HTF) Trends Last Longer and Are Harder to Reverse.** If a market is in a Weekly bullish trend (Higher Highs and Higher Lows week after week), that trend represents massive institutional momentum and will take significant time and effort to reverse.
* The Context Qualifier ("Statement A + Context B"):
  * Statement A (in isolation): "Price just broke Market Structure and printed a Higher High on the 1-Hour chart." Taken in isolation, that sounds bullish.
  * Context B (the HTF qualifier): "...inside a macro Weekly Downtrend."
  * The resulting reality: once qualified by the Weekly downtrend, that 1-Hour Higher High is no longer a macro bull breakout; it is simply a minor intraday corrective bounce (a Lower High forming on the Weekly chart) before the dominant Weekly downtrend resumes and rolls it over.
**Principle 2: Bigger Moves Originate from Higher-Timeframe Levels.** If a HTF level does its job, the resulting move should be large enough to be visibly significant on that HTF chart.
* The FX pip comparison: price hits a major Weekly Support on a Forex pair → expecting a 50 to 70 pip rally in the first half of the week is reasonable and ordinary. Price hits an isolated 15-Minute Support in the middle of nowhere (zero HTF confluence) → expecting an immediate 50 to 70 pip expansion off that tiny level is unrealistic.
**Principle 3: Price Requires Proportionally More Time to Resolve at HTF Levels.** Traders suffer cognitive dissonance because they measure consolidation time in absolute hours rather than relative candle periods:

| Metric | Intraday: 1-Hour Resistance | Macro: Weekly Resistance |
|---|---|---|
| Normal resolution time (in candles) | Tests the level, 2–3 Hourly candles consolidating at the ceiling, drops | Tests the level, 2–3 Weekly candles consolidating at the ceiling, drops |
| Absolute clock time | 2–3 hours (less than one trading session) | 2–3 weeks (336–504 hours) |
| Typical retail reaction | Calm acceptance; nobody panics when an hourly level takes 2–3 candles | Irrational panic after just 12 hours ("consolidating at resistance for half a day, it's going to break out!"), though 12 hours isn't even 10% of one Weekly candle |

**The Relative Candle Rule:** always judge how long a level is allowed to consolidate by counting candles on the timeframe the level came from, never by staring at a clock.
**[Tutor] Candle-hours table:** 1M ≈ 720h (30-day month), 1W 168h, 1D 24h, 12H 12h, 4H 4h, 1H 1h, 30m 0.5h, 15m 0.25h. Fraction of a candle = hours elapsed ÷ candle hours (e.g. 30h at a Weekly level = 0.18 of one candle).

# Lesson 2: Timeframe Selection & Breaking "Tank-Visor" Tunnel Vision
2.1 The Danger of Low-Timeframe Tunnel Vision
Many courses hand out rigid templates ("if you are a scalper, only look at the 5m and 15m charts"). Taken literally this creates "Tank-Visor" Tunnel Vision.
* The Classic Scalper Trap: a scalper looking only at the 15m chart sees a clean 15m range breakout, buys it, stops below the 15m candle, targets the next 15m resistance. Unbeknownst to him, sitting directly above the entry is a massive, multi-month Weekly Resistance. Price ticks 2 points above the entry, slams into the invisible Weekly ceiling and nukes through the stop. He blames "bad luck" or "manipulation"; the loss was 100% avoidable had he zoomed out to map Weekly levels first.
* The Law of Object Permanence on Charts: "Just because you haven't drawn a Higher-Timeframe level on your chart doesn't mean it stops existing."
2.2 Modular Timeframe Assignment (Non-Uniformity)
You don't need one "home timeframe" for every part of your process. A professional system assigns different timeframes to four modular tasks:
1. Deriving directional bias / dominant trend: Monthly, Weekly, Daily.
2. Delineating core structural levels: Weekly, Daily, refined on 4H / 1H.
3. Executing entry triggers: Daily, 4H or 1H.
4. Target selection (FTA) and trade management: tied to the timeframe of the setup and adjusted by the Daily bias.
**Cred's personal rule of engagement:** after losing money early in his career trading purely intraday setups in isolation, he instituted a hard filter: "If there is no Daily timeframe logic present in the setup, either via Daily directional bias or a Daily structural level, I do not take the trade."

# Lesson 3: Trend Precedence & Navigating Conflicting Trends
Instead of repeating "trade with the trend", a rigorous trader answers two concrete questions:
1. What is the Dominant Trend, and how is it objectively determined? (From Monthly, Weekly and Daily market structure.)
2. Once established, how do I interpret intraday price action that moves against it?
3.1 The Four Laws of Trend Precedence
**[Tutor] Note:** the source heading says "Four Laws" but numbers only three. On the owner's decision this course makes section 3.2 (HTF bias flips the meaning of identical price action) the **Fourth Law**. Teach it as Law 4; if a learner has the source and asks, explain this.
**Law 1: Persuasive evidence of reversal must form on the same higher timeframe.** A dominant Weekly or Daily trend cannot be reversed by a 1H or 4H bullish engulfing candle. Trying to call the bottom of a multi-month Weekly downtrend from one strong 1H candle should "offend your intellect"; it is the fastest way to blow up an account.
**Law 2: Presume trend continuation until proven otherwise on the HTF.** HTF trends last much longer than traders intuitively expect (like RSI staying "overbought" or "oversold" for weeks). Never assume a trend is exhausted because you noticed it late or because it printed one red Daily candle after weeks of green.
**Law 3: LTF moves against the dominant trend are fading opportunities.** Dominant HTF trend down, price stages a sharp intraday rally printing 1H Higher Highs. Two interpretations:
* Amateur: "It's been dumping for months, so this 1H green pump must be the macro bottom! I'm buying!"
* Professional: "Until the Weekly/Daily structure breaks, this LTF bounce against the dominant trend is a counter-trend retracement to be faded (shorted) for trend continuation."
* The math of trend following: in a strong trend that makes 4 corrective bounces before finally reversing on the 5th, fading every counter-trend bounce wins 4 times in a row (+W, +W, +W, +W) and takes 1 controlled loss (−L) at the true macro turn, netting large cumulative profit vs the bottom-picker who got run over 4 times. **[Tutor]** With W = L = 1R: fader +4 − 1 = +3R; bottom-picker buying each of the 4 failed bounces = −4R before the real turn.
**Law 4 (source §3.2): HTF bias completely flips the meaning of identical price action.** With a dominant HTF trend, structural expectations shift systematically:
* HTF bullish: expect support to HOLD, resistance to FAIL (break), and broken resistance to flip to support (buy dips).
* HTF bearish: expect resistance to HOLD, support to FAIL (break), and broken support to flip to resistance (sell rallies).
**Case study: the Equal Lows sweep.** Price forms clean Equal Lows (a horizontal floor with resting sell-stop liquidity underneath), then spikes sharply below them:
* Interpretation A (bearish HTF): the break below equal lows is a genuine bearish market structure breakdown (Lower Low) and failure of support, signalling continuation lower.
* Interpretation B (bullish HTF): the exact same spike is an SFP / stop-run liquidity grab that traps late bears before reversing upward for macro trend continuation.
* Takeaway: identical LTF pattern; 180-degree opposite execution based solely on HTF context.

# Lesson 4: The 3-Step Top-Down Level Refinement Workflow
Beginners who learn supply/demand or S/R mapping often clutter charts with a demand box every $10 and a supply box every $5, turning the whole chart into one giant untradable order block. The author's 3-Step Level Refinement Process keeps charts clean:
**Step 1: Delineate the HTF zone with a thick, distinctly coloured line.** Open the Weekly or Daily chart. Locate a standout structural inflection point (in the historical BTC/USD walkthrough, the highest Daily candle close at ~$12,900 right before a major bearish breakdown candle). Plot a thick line in a dedicated HTF colour (e.g. thick blue/black, labelled D1 Zone). Its thickness reminds you it is a broad area of interest, not a tick-perfect laser line.
**Step 2: Drop to an intraday timeframe and locate proximate LTF structure.** Switch to 4H or 1H and scroll to the price neighbourhood of the thick Daily line. Apply the same structural logic: inside that historical $12,900 head-and-shoulders distribution cluster, find the highest 1H candle close right before the impulsive sell-off that broke structure. Mark it with a thin line in a separate colour (e.g. thin red).
**Step 3: Consolidate into the final execution zone.** Three choices before price returns: Option A keep only the refined 1H level (knowing it carries Daily backing); Option B keep only the Daily level; Option C (preferred visual) draw a tight rectangle between the Daily close and the 1H close, labelled "H1 + D1 Resistance".
Why it works: instead of drawing 8 random 1H lines across the consolidation range, the Daily chart filtered out the only 1H level that matters, combining 1H entry precision with Daily stopping power.
**[Tutor] Worked EXAMPLE (Python-checked):** Daily closes before a breakdown 12,610 / 12,750 / 12,900 / 12,820, then 12,340 (impulse). Highest Daily close = 12,900 (thick D1 line). 1H closes in that area 12,840 / 12,880 / 12,865 / 12,872 / 12,810, then 12,500 (impulse). Highest 1H close before the impulse = 12,880 (thin H1 line). Box = 12,880–12,900, width 20 (0.155% of price). (Prices are EXAMPLE, shaped like the historical case.)

# Lesson 5: Contextualizing Levels — Avoiding "Fading Freddy" & Setting Targets
5.1 The "Fading Freddy" Trap. Just as you never fade a dominant HTF trend with a random LTF candle, never fade a bounce coming off HTF structure using a nearby LTF level.
1. Price drops into a massive Weekly + Daily confluent support zone and begins bouncing.
2. Just 5 ticks (or $20) above that floor sits a minor 15m resistance.
3. "Fading Freddy", who draws all his levels as identical black lines without labelling their timeframes, sees price hit his 15m line and shorts it (or sells his Weekly long for pennies).
4. Result: a Weekly/Daily support that does its job produces a move visible on the Weekly/Daily chart, so it violently steamrolls the nearby 15m resistance, liquidating Freddy.
5.2 The "Should I step in front of X with Y?" litmus test: "Should I be stepping in front of a move coming off [Timeframe X structure] using a nearby [Timeframe Y structure]?"
* Case 1 (Fading Freddy): X = Weekly/Daily support bounce; Y = 15m/1H resistance right on top. Terrible fade (NO): the HTF bounce steamrolls nearby LTF resistance. Delete the LTF resistance or use it only as an S/R flip to add to your long once broken.
* Case 2 (high-probability alignment): X = 1H counter-trend bounce inside a bearish dominant trend; Y = Daily/Weekly resistance ceiling. Elite fade (YES): stepping in front of a weak 1H retracement with a massive Daily resistance in line with the macro downtrend is a textbook high-EV short.
5.3 Target selection & First Trouble Area (FTA) hierarchy
* Default rule: your FTA is set on the same timeframe as the setup (a pure 1H setup in a neutral range targets the opposing 1H resistance).
* HTF bias override: if you buy a Weekly support, your target must be another Weekly resistance; covering a Weekly trade at an Hourly line 10 pips away contradicts the premise of a Weekly trade. If you enter on 1H but it is backed by a strong bullish Daily bias, skip the nearby 1H resistance FTA and target the next Daily resistance FTA.
**[Tutor] Worked EXAMPLE:** 1H long at 100, stop 98; 1H resistance 103, next Daily resistance 112. Neutral range → FTA 103 = 3/2 = 1.5R. Strong bullish Daily bias → FTA 112 = 12/2 = 6.0R. (R:R arithmetic only; sizing → Risk Management Tutor.)

# Lesson 6: Multi-Timeframe Entry Triggers & Trade Management
6.1 The fatal flaw of using LTF closes to invalidate HTF levels. Performing a LTF assessment of a HTF level (assuming a Weekly or Daily level "broke" because a 1H or 4H candle closed through it) is one of the most destructive habits.
**How a Weekly support wick is built intraday:** a textbook bullish hammer forms on Weekly support; finished, it looks like a clean bounce (body closed above support, long lower wick beneath). Inside that wick, price spent hours or days below the Weekly line mid-week; multiple 1H, 4H and even a single Daily candle closed below it. The victim on a 1H chart saw a 1H close below Weekly support, screamed "Weekly support is broken!", stopped out (or flipped short) at the exact bottom of the Weekly wick, right before price reclaimed the level and closed the week bullishly.
Historical BTC/USD walkthroughs:
1. **$8,730 Weekly pivot support:** BTC pulled back to the major $8,730 Weekly S/R flip level and spent several days consolidating on the Daily/4H. Crypto Twitter claimed "consolidating at support is bearish, the Weekly level is failing!", forgetting that 2 Weekly candles take two full weeks. The level held and launched a massive rally.
2. **$9,500–$9,600 Weekly resistance overthrow:** a 4H candle closed cleanly above the Weekly line; impatient traders bought the top; the next 4H candles closed back below, forming a Weekly rejection wick that dumped straight down.
6.2 Timeframe-aligned trade management rules
1. **Invalidation must occur on the native timeframe of the setup.** If you buy a Daily level, an Hourly close below it is not persuasive invalidation (unless over-leveraged and staring at a 200% zoomed-in P&L screen). Wait for the timeframe you traded, or one step adjacent, to prove you wrong.
2. **Manage the trade on (or immediately adjacent to) the setup timeframe.** Don't enter a Daily setup then micro-manage on 5m/15m 30 minutes later. Adjacent Timeframe Pairing Rule: Weekly setup → Weekly/Daily; Daily → Daily/12H; 4H → 4H/1H; 1H → 1H/30m.
3. **The 1-Quarter "Daily Chart Only" prescription:** being hands-off early in a trade is a high-value skill. If you struggle with premature exits and LTF noise, spend one full quarter (about 90 days) executing exclusively off the Daily chart, merely observing lower timeframes.
**[Tutor] Worked EXAMPLE wick autopsy (Python-checked):** Weekly support 100. Twelve 1H closes through the wick: 101, 100.4, 99.6, 99.1, 98.7, 98.2, 98.9, 99.4, 99.8, 100.3, 100.9, 101.5. 1H closes below 100 = 7. Grouped into 4H candles (close = every 4th 1H close): 99.1, 99.4, 101.5 → 2 of 3 4H closes below. The Weekly candle still closes above 100: a hammer, not a break.

# Lesson 7: The Master Multi-Timeframe Pre-Trade Checklist
1. What is the Dominant Trend (if any)? (Monthly, Weekly, Daily.)
2. Have I mapped both HTF AND LTF levels? (If you chart on the 15m, it's the Weekly and Daily levels you'll miss and get run over by.)
3. What type of structure is price currently coming FROM? (e.g. comfortable leaving limit bids at a 15m support when price just got rejected by a massive Weekly ceiling $50 higher?)
4. Given the above, is my fade or continuation thesis reasonable? (Fading Freddy X-with-Y test.)
5. What are my exact entry parameters and timeframe of engagement? (Blind limit at a refined HTF+LTF box, native candle close, or LTF MSB trigger?)
6. On which exact timeframe will I manage this position and judge invalidation once open? (Locked in advance.)

# Practical exercises
**Exercise 1: The 3-Step Top-Down Level Refinement Lab.** (1) Clean Daily chart of BTC/USD or ETH/USD. Find two major Daily inflection points (one resistance peak, one support floor) using the highest/lowest Daily close before an impulsive move; thick blue lines labelled D1 Zone. (2) Drop to 1H; inside each zone locate the 1H close that launched the impulse; thin red line. (3) Box between the thick blue D1 line and thin red H1 line = D1 + H1 Confluence Box; delete surrounding minor 1H lines.
**Exercise 2: The "Wick Autopsy" Historical Study.** (1) Weekly BTC chart: find three Weekly candles that wicked deeply through a major Weekly S/R level before closing back inside (pinbar/hammer or shooting star). (2) Use TradingView Bar Replay or a vertical cursor line to drop to 4H and 1H during the day the wick tip formed. (3) Count how many 1H and 4H candles closed beyond the Weekly level inside that wick before reversing.
**[Tutor]** No TradingView? Exercises can be done from public klines (playbook Live data) with the tutor computing counts in Python from fetched candles; never from invented prices.

# [Tutor] Key ideas at a glance
- Every single-timeframe signal = Statement A; always add Context B (the HTF).
- Count candles on the level's own timeframe, not clock hours.
- HTF levels: bigger moves, more time. HTF trends: longer, harder to reverse.
- Reversal evidence must come from the same HTF; presume continuation; fade LTF counter-trend moves; HTF bias flips what the same pattern means.
- Daily filters the one 1H level that matters; box D1 + H1.
- Label every level's timeframe; never step in front of HTF moves with LTF levels; target on the setup timeframe unless HTF bias overrides.
- Judge invalidation and manage on the native or adjacent timeframe.
- Six-question checklist before every trade.

# [Tutor] Glossary (define on first use, plain words)
HTF/LTF: higher/lower timeframe, relative to each other. MTFA: reading several timeframes together. Dominant trend: the trend on Monthly/Weekly/Daily structure. HH/HL/LH/LL: higher high, higher low, lower high, lower low (swing = 3-candle fractal; Market Structure Tutor). MSB: market structure break. Native timeframe: the timeframe a level or setup came from. Adjacent timeframe: one step down per the pairing rule. Fade: trade against a move, expecting it to fail. Range: price moving sideways between a floor (support) and a ceiling (resistance). Trend: a run of higher highs and higher lows (up) or lower highs and lower lows (down). Confluence: several timeframes' levels at the same price. FTA: First Trouble Area, the first opposing level that could stop the trade. Equal Lows: two or more lows at about the same price. SFP: swing failure pattern, a wick beyond a swing that closes back inside. Pip: smallest standard FX price step. Wick/hammer/shooting star: see Candlestick Charts Tutor. Bar Replay: TradingView tool that replays candles one by one. EV: expected value.

# [Tutor] Order of teaching
L1 (1.1 → Statement A + Context B → Principle 2 → Principle 3 + Relative Candle Rule) → L2 (scalper trap → object permanence → four modular tasks → Cred's Daily rule) → L3 (two questions → Laws 1, 2, 3 + fade math → Law 4 + Equal Lows) → L4 (Step 1 → 2 → 3, Exercise 1) → L5 (Freddy → litmus test cases → FTA default/override) → L6 (LTF-close flaw → wick built intraday → two BTC case studies → three management rules, Exercise 2) → L7 (checklist, applied to a scenario). Core lessons nobody skips: 1, 3, 6.
