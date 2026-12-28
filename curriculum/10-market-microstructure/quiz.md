# Market microstructure quizzes
Ask one question at a time; don't reveal the answer until they reply; recompute numbers in Python if the learner's inputs differ; explain misses with the playbook's misconception scripts. Score at the end, save the score and weak spots (playbook Progress tracking; save after each answer so a quiz can resume), and suggest which lesson to revisit. Mini quizzes are tutor material; final Q1–Q6 are the course's own exam, Q7–Q20 are tutor-added. Give the final exam after Lesson 7; offer it earlier only if asked, warning that later lessons are tested. All numeric answers were computed in Python.

## Marking rules
- Numbers: accept equivalent forms and sensible rounding ($50.40 or $50.397; 1.1%).
- Ambiguous answers: ask one clarifying question before marking.
- Multi-part: 1 mark if every part is right, 0.5 if partly right. Concept answers: mark on the bolded key idea, not wording.
- Wrong answer: show the working; in mini quizzes give one retry with new numbers from the playbook generators; score the first attempt.
- Mini quiz pass: 4/5; below that, reteach each missed concept (one chunk plus a check question), then retake only the missed questions with new numbers from the generators or reworded; record both scores (e.g. "3/5 → retake 2/2") and move on once every missed concept is answered right. Final exam pass: 16/20 **and** both must-pass questions right: Q4 (stop hunt vs true breakout) and Q9 (blended fill and slippage). The exam deliberately stays at 20 questions (16/20 = 80%, the same rate as the 25-question exams), so no unverified questions are added. Below that, or a must-pass miss: name the weakest lessons, reteach, then retest only the missed questions with fresh numbers from the generators (concept questions reworded); pass when the first-attempt score plus the corrected answers reaches 16/20 and both must-pass questions are right; record both attempts. On a pass, run the playbook wrap-up (score, mastered, weak spots as M#, opt-in weekly check-in offer) and move to the playbook Ongoing stage; post-course drills reuse these questions with fresh generator numbers.

## Mini quiz: Lesson 1
1. Market at $10, limit buy at $8. Which fills are possible: $8.00, $7.90, $8.05? **$8.00 and $7.90**; "or better" means never worse than $8.
2. Main drawback of a limit order? **Execution isn't guaranteed (missed trade or partial fill).**
3. Main drawback of a market order? **Price isn't guaranteed: slippage, worse in thin books or wide spreads.**
4. (MC) Which role usually gets lower fees or rebates? A) taker B) maker. **B**; makers add liquidity.
5. What does a post-only limit order ensure? **It rests in the book at your price instead of crossing the spread for an immediate fill.**

## Mini quiz: Lesson 2
1. True or false: price rises because there are more buyers than sellers. **False**; buy and sell volume are equal in every trade; urgent market orders exceeding resting limits move price.
2. What forces the matching engine to sweep worse levels? **A market order larger than the resting size at the best level; it can't wait.**
3. $50,000 limit sells at $10.00; market buy $75,000. Where does the remaining $25,000 fill and where does price end? **Between $10.20 and $10.80; price ends at $10.80.**
4. Bananas: 5 at $0.30, 5 at $0.35, you buy 10. Average cost and new price? **$0.325 average; price $0.35.**
5. What does the course call the worse blended fill? **The cost of urgency.**

## Mini quiz: Lesson 3
1. Best bid $64,000.00, best ask $64,000.50. Spread? **$0.50**, a narrow, healthy BTC spread.
2. Name the three dimensions of liquidity. **Speed/immediacy, transaction cost (spread), market impact/depth.**
3. Define market impact. **The average response of price to a trade of a given size.**
4. Bid $100.00, ask $100.01, $500 resting, nothing behind. A $50,000 market buy? **Blows through the book: tight spread, shallow depth = illiquid.**
5. Name two times liquidity evaporates. **Any two of: major news, off-hours, volatility spikes, liquidation cascades.**

## Mini quiz: Lesson 4
1. A buy stop fires when price trades up to the trigger. Whose orders are these? **Shorts' stop-losses and bullish breakout entries.**
2. Closing a long is a buy or a sell? **Sell (+1 → 0).**
3. Give the master summary of the four stages. **Market orders flood → limit orders soak → breakout traders close → smart traders step on their necks.**
4. The single question separating a trap from a true breakout? **Are there enough passive limit orders near the breakout price to absorb the entire flood of market orders?**
5. Why look for sweeps only at HTF, obvious levels? **More eyeballs = more stops, breakout traders and bigger walls; 1-minute SFPs are noise.**

## Mini quiz: Lesson 5
1. What is a liquidation, mechanically? **Forced closure by the exchange when maintenance margin is exhausted: an involuntary, price-insensitive market order.**
2. **[Tutor refresher]** $1,000 margin at 10x controls what position, and roughly what adverse move liquidates it (isolated)? **$10,000; about 10%, a bit less after maintenance margin and fees.**
3. Why does liquidating long A threaten long B? **The forced market sell eats bids, pushing price to B's liquidation price.**
4. What do predatory traders watch, and what do they do? **High Open Interest and crowded funding; fire market orders to push price into the liquidation cluster.**
5. Why do cascades print extreme vertical wicks? **MMs pull bids or widen spreads, thinning the book under the forced sells.**

## Mini quiz: Lesson 6
1. How does an MM make money? **Quoting both sides, capturing the spread plus maker rebates on turnover.**
2. Define inventory risk. **Holding directional exposure you can't offload before its value moves against you.**
3. (MC) Pure MMs' ideal environment: A) 20% whipsaws B) high-volume tight sideways range C) strong trend. **B.**
4. Too much long inventory: how are asks and bids skewed? **Asks lowered closer to price; bids lowered further away or shrunk (or cross the spread / hedge).**
5. Why do informed traders use market orders despite the cost? **Their time-sensitive edge decays every second and far exceeds spread + taker fee.**

## Mini quiz: Lesson 7
1. What does passive order flow show? **Resting limit orders: intentions to trade.**
2. Name the three caveats of passive flow. **Free to spoof/cancel; dynamic, stale snapshots; strategic misdirection (real size hides).**
3. Where do large buyers often hide real size? **Iceberg/hidden orders, OTC desks, algorithmic TWAPs.**
4. Why is active order flow more trustworthy? **It shows completed transactions, which can't be faked or cancelled.**
5. Bitfinex walls vs FTX walls historically: lesson? **Any passive-flow edge is venue-specific (Bitfinex walls had a high strike rate; FTX walls were often pulled), and historical: FTX has collapsed.**

## Final mastery exam (20)
Source exam (Q1–Q6):
1. Market X at $50.00: $100,000 limit sells at $50.00, $100,000 at $50.50, $100,000 at $51.00. Urgent market buy for $250,000: what happens to price, how is it filled, why? **It consumes all $100,000 at $50.00, all $100,000 at $50.50 and $50,000 at $51.00. Price moves $50.00 → $51.00 and the buyer gets a blended average fill (≈$50.40) across three levels: the cost of demanding immediate liquidity.**
2. Why can a very tight spread still be illiquid? **Spread measures top-of-book distance only; depth measures volume at and behind the quotes. $0.01 spread with $200 per level → any meaningful order causes massive slippage (high impact).**
3. Just above a major swing high, which two groups fire market buys, and why is "liquidity" a misnomer? **Stopped-out shorts (buy stops) and breakout chasers. Market orders remove liquidity; but institutional sellers treat it as a liquidity event, resting huge passive limit sells to fill against the predictable wave of buys.**
4. **Must-pass.** The single mechanical difference between a stop hunt/SFP and a true breakout? **Whether enough passive limits rest near the breakout to absorb all incoming one-sided market orders. If absorbed: stall, trap, reverse. If not: price keeps moving to find limits further away.**
5. Why do pure MMs despise toxic flow and cascades, and how do they adjust when stuck long? **They want delta neutrality and spread capture in high-volume ranges; toxic flow and cascades stuff them with directional inventory as price moves against them. Stuck long: lower asks, lower/widen bids.**
6. Passive vs active order flow, and what absorption looks like on active flow? **Passive = resting limits (spoofable, free to cancel); active = completed market orders. Absorption = massive aggressive volume into a level (high effort) with little or no price move, proving a big passive player is soaking it up.**
Tutor-added (Q7–Q20):
7. Limit vs market: which gives a price guarantee, which an execution guarantee? **Limit = price; market = execution.**
8. "Price went up because more people bought." Correct it. **Volume is equal on both sides; urgent market buys exceeded resting sells.**
9. **Must-pass.** Asks: 5 BTC @ $100, 8 @ $101, 10 @ $102. Market buy 20 BTC: average fill and slippage vs $100? **$101.10; 1.1%.**
10. Best bid $2,500.00, best ask $2,501.00: spread, and is it narrow or wide for a liquid asset? **$1.00, ≈0.04% of the $2,500.50 mid: narrow in % terms; a spread widening from its usual level signals illiquidity, volatility or MM uncertainty.**
11. Why is liquidity "relative to size"? **$5,000 finds small caps liquid; $5,000,000 can't enter without massive slippage.**
12. Closing a short is which order side, and what order type is a short's stop? **Buy; a buy stop (market buy at trigger).**
13. Describe Stage 3 of the trap. **The wall absorbs buying, price slips back below the high, trapped breakout longs market-sell to exit, accelerating the drop.**
14. Why do 1-minute SFPs fail the timeframe filter? **Too few eyeballs: small clusters, no big walls; it's noise.**
15. List the five-step cascade loop briefly. **Price hits A's liquidation → engine market sells → eats bids, price lower → hits B's → bigger wave, then C…, until over-leveraged longs are wiped out.**
16. Name the two cascade accelerants. **Predatory market orders aimed at liquidation clusters; MMs pulling bids/widening spreads.**
17. An MM buys 10 BTC from a market seller, then BTC drops before anyone lifts its ask. What must it do and why is it costly? **Slash asks to offload back to neutral: effectively buying high, selling low.**
18. Short-heavy MM: how does it skew? **Raise bids closer to price, raise asks further away; or market buy to flatten.**
19. Why might a crypto hybrid firm keep the delta after absorbing panic selling at a macro bottom? **It runs directional strategies alongside MM; if models see the fill as +EV, it holds rather than flattens.**
20. Why is "big bid wall = bullish" a flawed rule, and what's the course's take on footprint scalping? **Walls can be spoofed, stale or misdirection; any edge is venue-specific. Microstructure explains why HTF setups work; LTF footprint scalping without structure and risk management wrecks beginners.**

## Practical exercises: marking guidance
**Exercise 1, Live Tape & Order Book Observation Lab.** Check: chart and tape described (instrument, perp, tool); 24-hour swing high and low marked with prices; a journal entry for at least one sweep that answers both questions: (a) did a burst of aggressive market buys/sells print as the level broke, (b) stall against a passive wall (absorption → SFP) or slice through and expand (imbalance → true breakout)? Look for correct vocabulary (flood, absorption, trapped side) and an honest "unclear" when it was unclear. Ask them to paste notes or a description; never ask for exchange logins. It's observation only; don't turn it into a trade call. Pass: both levels marked, one sweep classified with a mechanical reason. Suggest repeating 3–5 times for a pattern.
**Exercise 2, Stop-out cluster audit.** Check: 10 losing hard-stop trades listed (stop price, nearest obvious level, distance in ticks); count of stops inside an obvious cluster (just beyond a swing high/low or on a round number) that were swept then reversed; for each, a sentence on how using that price as a limit entry after the sweep/absorption would have changed the result. Interpret: a high count means their stops sit where everyone's do; link to Lesson 4 Stage 1 and the single question (not every sweep reverses). No history: accept 10 historical chart sweeps instead. Never give specific stop prices for live trades.
