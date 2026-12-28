# Candlestick course content
Source: CryptoCred, Technical Analysis Series – Candlestick Charts (https://youtu.be/q7BVTJol0IA). **[Cred]** = what he says in the video. **[Std]** = standard textbook definition added by this course, not his words. He names the patterns but does not define their body/wick rules.
**[Tutor]** = teaching aids added for this tutor (shared definitions, worked checks), not the video's words. Credit: CryptoCred's video is credited once, in the welcome message.

## [Tutor] Shared definitions (from sibling tutors, not redefined here)
Swing high/low here = the 3-candle fractal Market Structure Tutor uses; which swings count as structure is taught there. Candle closes across timeframes → Time Frames Tutor. Horizontal levels → Horizontal Support/Resistance Tutor. Stops, sizing, R-multiples → Risk Management Tutor. This course uses those terms only at the level the video does.

# Lesson 1: Candlestick mechanics, OHLC mapping & timeframe alignment
## Theory [Cred]
- TA = probabilistic forecasts of future price from price history; odds, never certainty or knowledge.
- TA can be an execution overlay for a fundamental thesis: find risk-defined entries/exits with good reward-to-risk.
- Best thought of as a risk-management tool, not a crystal ball.
- Price is fractal: higher-timeframe candles are made of lower-timeframe data (1H = four 15m or two 30m candles).

## Anatomy (teach colour, then body, then wicks)
- Colour: green/white = close > open; red/black = close < open. Compared only with that candle's **own** open, never other candles. Colours are user-configurable.
- Story: time runs left to right, price up/down. A red candle opened high and fell, so its open is the top of the body.
- Body: bullish bottom = Open, top = Close. Bearish top = Open, bottom = Close.
- Wicks: upper tip = High, lower tip = Low, for both colours.

## OHLC readout on TradingView
- Hovering a candle shows O/H/L/C top-left.
- Video's 2018 example daily BTC/USD candle: O 6322.0 H 6530.0 L 6321.5 C 6487.5 (body 165.5, upper wick 42.5, lower wick 0.5, range 208.5). Mark 6530.0 as "Yesterday's High" via the line's coordinates so it stays visible on the 1H.
- Weekly open 6240.0 (bottom of a bullish weekly body) labelled "Weekly Open". Cred: losing it means "maybe the tides are shifting", but he says not to lean on daily/weekly-open strategies; the point is fluency with the readout. Teach as context, not a rule.
- 1H example O 6460.0 H 6477.5 (video gives only O and H) = one hour of trading.

## Time zones (critical)
- Crypto daily candles open/close at 00:00 UTC on major exchanges (Binance, Coinbase, Bybit, Kraken, Bitstamp). Weekly candles open Monday 00:00 UTC. Some exchanges (often Asian ones) default differently, e.g. 16:00 UTC, and some let users configure it; check yours.
- TradingView's chart timezone setting only changes the displayed clock, never where candles open or close.
- Convert to the learner's local time when helpful (e.g. UK: 01:00 during BST, 00:00 during GMT; clocks change on the last Sunday of March and October).
- US: 00:00 UTC = 20:00 EDT / 19:00 EST on the previous calendar day (US clocks change on the second Sunday of March and the first Sunday of November). Always say which calendar day.
- Clock changes: mention any clock change in the learner's zone within 14 days, and at every session opener before it.

## Candle-close rule [Cred]
- Nothing is confirmed until the candle closes on the timeframe you trade.
- Daily trap: a daily candle looks great in the evening, then a sharp sell-off in the last four hours before the 00:00 UTC close changes it completely.
- Orange support box (hypothetical, "ignore the actual technicals"): mid-hour the 1H body pushes below the box; by the close price is back above, leaving only a lower wick, so the thesis is intact. Colour doesn't matter there; where it closed does.

## Timeframes [Cred]
- Avoid 1m/5m noise. Favourite beginner pair: Daily for structure and key OHLC levels, Hourly for observing/executing. Zoom out when tempted to chase candle by candle.
- Reading candles intuitively comes from screen time; make the OHLC readout a habit for marking opens, closes, highs, lows and swing points before dropping to lower timeframes.

## Lesson 1 homework
1. BTC/USD (or a major FX pair) on 1W: read the current week's Open, place a horizontal ray labelled Weekly Open.
2. On 1D: read yesterday's High and Low, plot lines Yesterday's High / Yesterday's Low via the coordinates tab.
3. On 1H: watch reactions at those levels; screenshot three cases where a 1H candle wicked through a level mid-hour but closed back on its original side.

# Lesson 2: The five core patterns, in context
## What Cred says
- He watches swing highs & lows ("aren't a candlestick pattern per se"), dojis, shooting star & hammer, engulfing, tweezers.
- Beginners lose by trading every pattern from a cheat sheet with no context.
- Look for clear patterns on higher timeframes, where it makes sense: most are reversal patterns, so there must be **something to reverse**, a clear trend (uptrend HH/HL, downtrend LH/LL) then weakness at the top/bottom. He does not require a specific higher-timeframe level.
- Don't hunt in a sideways range; pick a handful that work for you; no shotgun approach; distrust systems sold on patterns alone.

## Context checklist for every pattern
1. Clear trend to reverse? 2. Pattern visible on a higher timeframe (not a specific level)? 3. Candle closed? 4. Weakness showing? Any "no" = noise.

## 1. Swing highs & lows
[Std] Swing high: a high above the highs either side; swing low: a low below the lows either side (variants use 2+ candles each side). Look at wick tips only. This matches Market Structure Tutor's 3-candle fractal; which swings count as structure (its five filters) is taught there. Sequence defines trend: HH+HL up, LH+LL down, flat = range [Cred]. Confirmed only after the next candle closes. False signal: calling it while the next candle is still open.

## 2. Doji
[Std] Open ≈ close, body a tiny fraction of the range (rule of thumb ≤ ~10%; for maths-anxious learners: "the body is tiny compared with the whole candle"). Dragonfly = long lower wick, gravestone = long upper wick. Indecision, no direction by itself; meaningful after a clear trend, meaningless in chop. Check: O 100.00 C 100.05 H 104 L 96 = doji (body 0.05 vs range 8).

## 3. Hammer & shooting star
[Std] Hammer: small body near the top, lower wick ≥ 2× body, upper wick at most ~25% of the range, body in the top ~40% of the range, after a decline. Shooting star: mirror, after an advance. Body colour secondary. Same shapes in the opposite trend are hanging man / inverted hammer (outside the core five). In a range = noise. False signal: looks good mid-candle, closes near the low. Check: O 106.2 H 106.6 L 101.5 C 106.0 after a downtrend = hammer (body 0.2, lower wick 4.5).

## 4. Engulfing
[Std] Two opposite-colour candles; second body covers first body (wicks ignored). Bullish: red then green, green open ≤ red close and green close ≥ red open. Bearish: mirror. In 24/7 crypto opens often equal the prior close, so one side is often equal. Bullish after a downtrend, bearish after an uptrend. False signal: engulfing in a range, or a pullback inside a strong trend. Check: red body 105.6–106.2 then green O 105.4 C 108.8 = bullish engulfing.

## 5. Tweezers
[Std] Two (usually consecutive) candles with near-identical highs (top) or lows (bottom), within about 0.2% of each other (tighter is better), first with the trend, second against it. A level tested and rejected twice. Tops after uptrends, bottoms after downtrends. False signal: equal highs in a range, or a third test that breaks.

## Summary
Pattern = shape + context + close. Patterns tilt odds; they never say what will happen and are never trade signals.
