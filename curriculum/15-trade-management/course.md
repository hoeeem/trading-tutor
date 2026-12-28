# Trade Management: course content
Based on CryptoCred's lecture "Technical Analysis Series - Trade Management", Part II of his FTA and Trade Management material. Source timestamps are hidden. The lecture is short, so it is expanded into five lessons: source material is untagged; anything the tutor adds is tagged **[Tutor]** and uses only the lecture, the companion FTA lecture and the shared definitions below. Delivery rules live in tutor-playbook.md; tests in quiz.md. The FTA lecture itself (three FTA roles, the matrix, entry FTA) is taught by the **First Trouble Area Tutor** (../13-first-trouble-area/course.md); L5 carries a short refresher so this course stands alone.

**Historical examples:** every price below (BTC $6,150 / $6,700 / $6,900 / $7,070 / $7,300, the BCH/BTC Weekly range) comes from older market cycles in the lectures. They teach the logic only. Always say "in this historical example"; they are never current levels.

## [Tutor] Shared definitions (reused from sibling tutors; don't redefine differently)
- **Swing high / swing low:** 3-candle fractal, as in the Market Structure Tutor. **Higher Low (HL)** = a swing low above the prior swing low. **MSB** = a close beyond the prior swing high (bullish) or swing low (bearish).
- **S/R, S/R flip, SFP, CDC:** as in the Horizontal Support/Resistance Tutor. S/R flip = broken resistance acting as support (or the reverse). SFP = price wicks beyond a swing high/low and closes back inside. CDC (Clean Double Close) = a 2-candle trap: one candle closes beyond the level, the very next closes back inside.
- **Timeframe basics** (HTF/LTF, native timeframe): Time Frames Tutor. **R multiple:** reward ÷ risk, risk = |entry − stop|; sizing in depth: Risk Management Tutor.
- **FTA (First Trouble Area)** = the nearest reasonable S/R in the path of price; **FTA #1** = management FTA one timeframe lower; **FTA #2** = TP FTA on the native timeframe (First Trouble Area Tutor; refresher in 5.4).

## [Tutor] Glossary
**Trade management** = every decision between opening a position and fully closing it. **Set and Forget** = leave every trade to hit its original stop or target. **Intervention** = any manual change after entry (moving the stop, partials, early close, adding). **Evidence / alignment** = price developments since entry that agree (or disagree) with the thesis. **Paired timeframes** = the entry timeframe plus one below. **Asymmetric intervention** = meddling with winners while leaving losers to the full stop. **Cut** = manual exit before the stop. **Scratch** = exit at about breakeven or a tiny loss. **Expiry date / time window** = how long a setup has to show its expected behaviour. **Trapped-trader setup** = SFP, CDC, failed breakout. **Momentum continuation setup** = MSB, range breakout. **Fade** = trading against the move into a level. **Absorption** = aggressive orders soaked up at a level without follow-through. **Trailing stop** = stop moved behind each new confirmed structure. **Fixed TP** = a resting take-profit at the opposing boundary. **Mean reversion** = price returning to the middle/other side of a range. **Evolved R** = reward still available from here ÷ risk you would now carry from here. **Dead Zone** = the post-entry middle space with nothing to manage. **Breakeven (BE)** = stop at the entry price. **Partial** = closing part of a position. **Hammer / shooting star / pinbar / bearish engulfing** = candle patterns (Candlestick Charts Tutor).

## [Tutor] Formula sheet (compute in Python before stating; tm_calc.py)
- Planned R = |target − entry| ÷ |entry − stop|. Open profit in R = |now − entry| ÷ original risk. % of target captured = |now − entry| ÷ |target − entry|.
- **Evolved R** = |target − now| ÷ |now − stop'| (stop' = the stop you would hold from here). Always name the denominator.
- R saved by cutting = Σ(1 − |cut R|) over cut trades. Equity curve = running sum of trade R; compare "as taken" vs "with cuts" vs set-and-forget.
- Worked EXAMPLE (the 35/40 rule, verified): long 2R trade, 20-point stop, 40-point target; a thrust goes +35 → open profit 1.75R, 87.5% of target, 5 points left. Stop at breakeven: evolved R = 5 ÷ 35 ≈ 0.14R. Stop still original (55 points away): 5 ÷ 55 ≈ 0.09R.

## [Tutor] Fact-check notes (all numbers checked in Python, tm_check.py)
1. The source's "0.14R Evolved R" = 5 remaining points ÷ 35 points of open profit at risk (stop at breakeven). It is **not** 5 ÷ 20 (= 0.25 of the original R). The tutor states the denominator every time.
2. "Bank the 85%+ move": 35/40 = 87.5% of the target distance, consistent with "85%+"; 1.75R of a 2R plan.
3. The lecture cuts at −0.2R/−0.4R while the practical exercise uses −0.3R to −0.5R: both are illustrative ranges, not rules; the exercise range is used for the audit.
4. The source's time-window table gives no candle counts; any counts in generators are [Tutor] EXAMPLE values, never course rules.
5. Spelling made en-GB; stray part-numbering markers removed. No other numerical errors found.

## [Tutor] Teaching order
L0 placement → L1 → L2 → L3 → L4 → L5 → final exam. The practical exercise (journal audit) is set after L3's mini quiz (time-window part added after L4); long homework, checked each session.

---
## Lesson 1: Trade management basics
### 1.1 "Trade management is where good trade ideas go to die"
Trade management is every decision made between opening a position and fully closing it. Many traders are brilliant chartists who map great entries, stops and targets, yet still lose money because they sabotage live positions between point A and point B.
[Tutor] Picture two traders with the same entries, stops and targets: one leaves them alone, one fiddles. Their results can differ completely, and only management explains the gap.
### 1.2 The intervention audit (set-and-forget vs managed)
**Step 1, audit your journal:** before actively managing trades, run an evidence-based audit: what would my net returns be over the last X trades if I had left every trade completely untouched ("set and forget") to hit its original stop or target?
[Tutor] How to run it: for each past trade write the R you actually got and the R it would have got untouched (+planned R if the target was hit first, −1R if the stop was hit first). Sum both columns. If set-and-forget wins, your interventions are costing you; if managed wins, your interventions are adding value. Either way you now manage from evidence, not feelings. In R only: no money amounts.
### 1.3 The Dead Zone
**Respect the post-entry "Dead Zone":** right after entry, while price oscillates normally in the middle space between entry, stop and management FTA, there is nothing to manage. Sit on your hands, turn off your P&L display, and wait until price either reaches an FTA or invalidates your thesis.
[Tutor] Management needs a trigger (evidence, time, an FTA). No trigger, no action.

## Lesson 2: Evidence-based management
### 2.1 Continuous evidence building ("like a courtroom lawyer")
**Step 2:** once live, weigh evidence for and against your thesis: "Are price developments since my entry aligned with what should be happening if my thesis is right?"
### 2.2 The paired-timeframe rule
To avoid faking yourself out on 1-minute noise while still catching genuine shifts, monitor the entry timeframe plus one below: Weekly → Weekly + Daily; Daily → Daily + 12H/6H/4H; 4H/1H → 1H + 30m/15m. Cred personally manages many Weekly/Daily level trades using hourly (1H) candle closes once price enters the HTF zone.
### 2.3 Thesis alignment: BTC/USD 1H at Weekly levels (historical example)
- *$6,150 Weekly resistance (misalignment → early bailout):* Cred expected resistance. Instead, on the 1H, price closed above 6,150, pulled back to test it from above, printed a bullish hammer, swept a local high without dropping back below, and logged half a day of consecutive 1H closes above 6,150. "Is price using this line as resistance or support?" → support. Any short at 6,150 had to be cut immediately rather than waiting for a full stop-out.
- *$6,700 Weekly resistance (full alignment → hold with conviction):* price poked above for one candle, immediately closed back below on the 1H (Cred's entry trigger), retested the underside of 6,700 twice with every subsequent 1H candle closing below, then printed a massive bearish engulfing cascade. Price action aligned 100% with resistance holding, so the trade warranted zero premature tampering.
[Tutor] The question is always the same: "Is price treating my level the way my thesis says it should?" Closes count more than wicks.

## Lesson 3: Managing both sides of a trade
### 3.1 Asymmetric intervention
One of the biggest hypocrisies in retail trading is asymmetric intervention: the instant a trade is in profit (+0.5R), traders become hyper-interventionist (choking stops, micro-partials, constant meddling); yet when a trade prints clear evidence the thesis is wrong, they mutter "I have a hard stop-loss, it's in God's hands now" and passively eat a full −1.0R.
### 3.2 The equity-curve secret
A beginner's journal shows chopped-up winners (+0.5R, +0.8R) paired with full-sized losers (−1.0R, −1.0R, −1.0R). Actively managing the losing side (cutting a broken thesis for −0.2R or −0.4R instead of the full −1.0R) dramatically transforms your equity curve.
[Tutor] EXAMPLE: winners +0.5, +0.8, +0.6 and three −1R losers sum to −1.1R; the same losers cut at −0.3R sum to +1.0R. Same entries, different management.
### 3.3 Three scenarios to cut a trade BEFORE the stop is hit
1. You sold resistance and price flipped it into support: price closes above, pulls back, and prints consecutive hourly closes holding the top of your resistance as a floor → thesis dead; exit before your stop is tagged (re-enter only if it drops back below).
2. You faded an impulsive move into structure and zero counter-party shows up: you step in front of a fast rally at resistance and sellers are nowhere to be seen.
3. You bought support, got a weak bounce, and price closes below it: don't wait for the lower wick extreme to be swept if candle bodies are already accepting below support.
**R saved:** each loser cut at −c R instead of −1R saves (1 − c) R. [Tutor] EXAMPLE: 6 of 10 losers cut at −0.3R save 6 × 0.7 = 4.2R; at −0.5R, 3.0R. Cutting is for evidence, not fear: a cut without one of these triggers is just meddling.

## Lesson 4: Time-based management
### 4.1 "Some trade ideas have an expiry date"
Many setups are time-sensitive as well as price-sensitive. "If you are not seeing what you expect to see WHEN you should be seeing it, that in itself is an exit signal."
| Setup category | Expected velocity / window | Red flag when time expires |
|---|---|---|
| 1. Trapped-trader setups (SFPs, CDCs, failed breakouts) | Immediate, fast rejection: relies on offside breakout traders being squeezed and puking in panic | Price lingers near the level instead of rejecting quickly: trapped traders get time to exit at breakeven or a tiny loss, shifting probabilities from trap to genuine breakout |
| 2. Momentum continuation (MSBs, range breakouts) | Immediate follow-through: once a multi-touch level breaks, offside participants should be forced to cover rapidly | Price breaks a major level and immediately stalls/hovers on the line: aggressive buyers are being absorbed, invalidating the momentum premise |
| 3. Standard S/R fades | Timely bounce/rejection away from structure (scaled to the timeframe) | Price hugs a resistance ceiling and consolidates tightly against it (higher lows into resistance): supply is being exhausted and the level is preparing to break upward |
### 4.2 Trade scratch walkthrough: BTC/USD $6,900–$7,070 short (historical example)
After BTC broke above the 6,900 Daily range low, Cred shorted an intraday resistance confluence box at 7,070, expecting a fast rejection back to 6,900. Instead of rejecting quickly via a shooting star/pinbar, price consolidated inside and above the 7,070 box for multiple hours and printed a local higher high. Recognising the time window had expired, Cred cut the short for a tiny scratch loss, right before BTC blasted vertically past 7,300+ (diagram `time_decay`).
[Tutor] Write the window down before entry ("a trap should reject within a few candles of my timeframe"); then time becomes evidence like price.

## Lesson 5: Trailing vs fixed targets, evolved R and the FTAs
### 5.1 Trending vs ranging
- **Trending environment:** use a trailing stop (beneath each confirmed higher low on a 4H/Daily uptrend) so you don't cap upside when resistance levels are being steamrolled. Caveat: trailing stops under obvious swing lows are vulnerable to trend shakeout wicks.
- **Ranging / mean-reverting environment:** use a fixed take-profit at the opposing range boundary (FTA); a trailing stop inside a range instead of taking profit at resistance lets price mean-revert all the way back to your entry.
### 5.2 When evolving R flashes red with no new structure (the 35/40 point rule)
You enter a 2R trade (20-point stop, 40-point target) and one giant thrust candle shoots 35 points in your favour (5 points shy of target), leaving no intermediate swing structure to trail behind. Rather than moving the stop to breakeven and risking a 35-point round-trip to make the last 5 points (0.14R evolved R: 5 ÷ 35, Fact-check note 1), simply close manually at market and bank the 85%+ move (35/40 = 87.5%) (diagram `evolved_r`).
### 5.3 The Dead Zone revisited
Between entry and the first FTA, with no contrary evidence and the time window still open, the answer is still "nothing to manage" (1.3). [Tutor] Management triggers in this course: contrary evidence (L2–L3), an expired window (L4), structure to trail behind or a range boundary (5.1), a thrust that collapses evolved R (5.2), and an FTA (5.4). Everything else is Dead Zone.
### 5.4 [Tutor] How FTA #1 and FTA #2 feed management (refresher from the FTA lecture)
- **FTA #2** = the take-profit on the trade's native timeframe (Weekly idea → nearest opposing Weekly level). **FTA #1** = the first significant intermediate obstacle, usually one timeframe lower (a Daily level inside a Weekly trade).
- **At FTA #1:** a stall signals weakness (aggressive: close early in profit; conservative: be ready to stomach a retest of entry); a clean break and flip validates the thesis (trail behind it, add on the flip, or do nothing when little is at stake).
- **Swing Trade Graveyard:** moving the stop to breakeven on the first reaction, before FTA #1 breaks, gets you stopped on the normal retest of entry just before the real move. Wait for FTA #1 to break before trailing.
- So: FTA #1 is a management trigger; FTA #2 is the fixed exit in ranges and the reference for evolved R. Full treatment: the First Trouble Area Tutor, if the learner has it.

## Practical exercise: the losing-side & time-decay journal audit (source: Practical Exercise 2)
Review the last 10 full-sized −1.0R stop-outs in your trading journal:
- In how many did price print clear contrary evidence (e.g. consecutive hourly closes flipping your resistance into support, as at BTC 6,150) or violate the setup's time window (lingering at resistance for hours on an SFP/trap setup, as at BTC 7,070) long before hitting your hard stop?
- Calculate how many R of drawdown you would have saved by cutting those misaligned trades at −0.3R to −0.5R.
[Tutor] In R only: never money amounts, account size or P&L. Learners without a journal: use 10 historical −1R examples the tutor describes, or start logging now and run it later (long homework). Mastery exam: see quiz.md.
