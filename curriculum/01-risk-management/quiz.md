# Risk management quizzes
Ask one question at a time; don't reveal the answer until they reply; recompute any numbers in Python if the learner's inputs differ; explain misses with the playbook's misconception scripts. Score at the end, save the score and weak spots (see the playbook's Progress tracking; save after each answer so a quiz can resume), and suggest which lesson to revisit. All numeric answers below were computed in Python. Mini quizzes are tutor material; final Q1–Q7 are the course's own exam. Give the final exam after Lesson 7; offer it earlier only if the learner asks, warning that later lessons are tested.

## Marking rules
- Numbers: accept equivalent forms ($12,500, 12.5k, 12500) and rounding to the precision shown (e.g. 28.6% or 29%; 0.14R or 1/7R). Exam Q4 streak: accept 82–83%.
- Missing units or ambiguous answers ("500"): ask one clarifying question ("$500 of risk, or a $500 position?") before marking.
- Multi-part questions: 1 mark only if every part is right; 0.5 if one part is right. Concept answers: mark on the bolded key idea, not exact wording.
- A wrong answer: show the working and the misconception script, then go to the next question; retries happen in the Retake rule below. Score first attempts only.
- Mini quiz pass: 4/5. **Retake rule:** below 4/5, reteach the missed concepts (log each as a weak spot), then retest only the missed questions with fresh numbers (generators) or reworded for concept questions; pass = all retest questions right; if a retest question is missed again, reteach once more with a different example and retest it once more, then move on keeping it as a weak spot; record e.g. "L2 3/5 → retake 2/2". The first-attempt score stays on record.
- Save after every answer (score so far and next question), so any quiz or exam resumes at the next unanswered question.

## Mini quiz: Lesson 1
1. What is the Prime Directive? **"Never risk your ability to take risk."**
2. Name the two things solvency buys. **Time to experiment for alpha; dry powder for asymmetric opportunities.**
3. (MC) "Price will close consecutively above X to confirm breakout" is invalidated by: A) a wick below X B) a close back below X on the relevant timeframe C) time expiring. **B**; intrabar wicks are tolerated.
4. Tiny compressed inside candles for hours after an event invalidates which type? **Volatility-based**: stagnation kills the trapped-participants premise.
5. You hold a failed NY-session momentum trade into the Tokyo open hoping for a bailout. What rule did you break? **Time/session velocity invalidation; window expired → out.**

## Mini quiz: Lesson 2
1. (MC) Which stop guarantees execution? A) limit stop B) market stop. **B**; costs slippage and taker fees.
2. What's the danger of a limit stop in a gap? **Price skips it, it doesn't fill → uncapped runaway loss.**
3. State the blank-chart eye test. **"Would I want to BUY where my long gets stopped out (or SELL where my short gets stopped)?" Yes → stop is badly placed.**
4. Multi-week BTC bottom thesis in a $38k–$42k zone with a 1-minute swing-low stop: problem? **Timeframe mixing → premature stop-outs; use a wider structural or soft stop (experienced) / wider hard stop.**
5. Why is the conservative stop on the bearish S/R-flip short above the prior swing high? **A bearish structure thesis means price has no business printing a higher high.**

## Mini quiz: Lesson 3
1. $10,000 account, 3% risk: dollar risk? **$300**, lost if stopped, not the position size.
2. $20,000, 1% risk, stop 2.5%: dollar risk and notional? **$200; $200/0.025 = $8,000** (40% of account).
3. $5,000, 2% risk, stop 8%: notional? **$100/0.08 = $1,250.**
4. Why is flat fixed-% risk flawed? **Assumes equal EV and frequency for all setups; under-allocates to best edge, over-allocates to noise.**
5. Match: quarterly A+ macro setup → tier and risk? **Tier 3, 3–5%.** Ten-a-day coin-toss scalp? **Tier 1, 0.1–0.25% or skip.**

## Mini quiz: Lesson 4
1. Stop $40 below entry, target $100 above: R? **2.5R.**
2. Breakeven win rate for 2.5R? **1/3.5 = 28.6%.**
3. 14 winners out of 40 trades: win rate? **35%.**
4. Breakeven WR for a 0.8R mean-reversion target? **1/1.8 = 55.6%.**
5. Which camp targets 1–1.5R with 55–70% win rate? **Low-R/high-WR (range/mean reversion).**

## Mini quiz: Lesson 5
1. Buy $200, stop $180, target $260 (3R). Price at $250, stalling at resistance, stop untouched. Evolved R? **10/70 = 0.14R.**
2. Short $100, stop $110, target $80 (2R). Price at $82, curling up. Evolved R? **2/28 = 0.07R** → trail or take profit.
3. Does Evolving R mean closing every trade halfway? **No; it's a wake-up call near target, not a mandate.**
4. What should beginners start with and why? **"Set and Forget" with conservative FTA targets so the journal collects clean data.**
5. When is a BE stop justified? **When a return to entry genuinely invalidates the thesis, e.g. after an impulsive news breakout or extreme liquidation wick needing immediate continuation.**

## Mini quiz: Lesson 6
1. Gain needed after a 25% drawdown? **(1/0.75 − 1) = 33.3%.**
2. Account falls $10,000 → $6,000: drawdown and gain needed? **40%; 66.7%.**
3. At 40% WR, probability of at least 5 losses in a row over 50 trades? **83.5%.**
4. Name two of the five fatal streak mistakes. **Any of: Martingaling; forcing parity; fake humility in winning streaks; cross-contaminating confidence; ditching a proven setup after 3–4 losses without checking variance vs regime.**
5. Step-down ladder: baseline 3%, 2–3 rule-following losses, then another streak. Risk? **2% then 1%; step back up after 2–3 clean winners.**

## Mini quiz: Lesson 7
1. $10,000 position at 5x: collateral? **$2,000.**
2. Does the leverage slider change P&L? **No; position size does. Leverage sets collateral and liquidation distance.**
3. Rough adverse move that liquidates at 10x? **~10%** (1/10, before maintenance margin; course example: 25x ≈ 4%).
4. Isolated vs cross: what's at risk on liquidation? **Isolated: that position's margin. Cross: 100% of the trading account.**
5. Name three OpSec rules. **Any three: unique email per exchange; hardware keys/authenticator, never SMS 2FA; never reuse passwords; bookmark exchange URLs; never type a seed into a browser pop-up; treat unsolicited DMs as impersonators.**

## Final mastery exam (25)
Pass mark 20/25 (tutor-set; the course gives none) **and** both must-pass questions right: Q1 (dollar risk and notional) and Q2 (leverage doesn't change the loss at the stop). Q1–Q7 are the course exam. Lessons tested: L1 Q25; L2 Q17–19; L3 Q1, Q8, Q9; L4 Q4, Q10, Q11, Q20; L5 Q3, Q5, Q14; L6 Q4, Q7, Q12, Q13, Q15, Q23, Q24; L7 Q2, Q6, Q16, Q21, Q22. Save after each answer; a half-finished exam resumes at the next unanswered question with its score so far (don't restart it). Below 20, or a must-pass miss: list the missed lessons, log the weak spots, revisit them (targeted review with the generators), then retest only the missed questions with fresh numbers (concept questions reworded); pass when the first-attempt score plus the corrected answers reaches 20/25 and both must-pass questions are right. 20 or more: run the playbook's Course wrap-up and Ongoing stage.
1. **Must-pass.** $25,000 account, A+ setup, stop 4% away, risk 2%. Dollar risk and notional? **$500; $500/0.04 = $12,500.**
2. **Must-pass.** Two traders buy $20,000 BTC perps at $60,000, hard stop $58,800 (2%). X at 2x, Y at 20x. Who loses more? **Neither; both lose $400 (excl. fees/slippage). Leverage only changes collateral ($10,000 vs $1,000) and liquidation distance.**
3. Why is moving a long's stop to BE right after a small bounce off support usually a technical contradiction? **The stop is a sell order; on a normal retest you'd sell at support, becoming bearish where you were just bullish, for psychological comfort.**
4. Strategy averages 1.5R. Minimum win rate, and probability of at least 4 losses in a row over 50 trades at 50% actual WR? **1/(1+1.5) = 40%. ≈83% (about 55% for 5 in a row, about 32% for 6).**
5. Long $100, stop $80 (20 risk), target $160 (60, 3R). Price at $150 with bearish divergence at resistance, stop untouched. Evolved R? **Remaining 10; at risk 70; 10/70 = 0.14R → trail or lock in.**
6. 2% risk longs in five alts (DeFi, L1, gaming, AI, meme). Why a violation? **Downside correlations converge to +1.0; 10% correlated directional risk on one macro bet.**
7. Range setups lose 4 in a row while trend breakouts win 3 in a row: adjust? **Diagnostic of a shift from ranging to trending; don't cut risk on winning trend setups; press them while stepping down risk and applying the A+ filter on cold range setups.**
8. $40,000, 1.5% risk, stop 3%: dollar risk and notional? **$600; $20,000.**
9. $8,000 account, Tier 1 marginal scalp. Which risk range does the tier allow, and at 0.25% with a 1% stop what's the dollar risk and notional? **0.1–0.25%; $20 risk → $2,000 notional.**
10. Breakeven WR at 1.2R? **1/2.2 = 45.5%.**
11. 2R strategy winning 30%: expectancy per trade (WR×R − loss rate)? **0.6 − 0.7 = −0.1R**: below the 33.3% breakeven, loses money.
12. Gain needed after a 15% drawdown? **17.6%.**
13. Gain needed after 60%? **150%.**
14. Long $105, stop $100, target $120 (3R); price now $118, stalling in front of the target. Evolved R? **2/18 = 0.11R.**
15. At 60% WR, probability of at least 4 losses in a row in 50 trades? **54.4%.**
16. $10,000 notional at 10x: collateral and rough liquidation distance? **$1,000; ~10%.**
17. Which stop type should developing traders use? **Hard stops exclusively until thesis selection and execution are second nature.**
18. Market stop vs limit stop in a fast market: which and why? **Market; guaranteed execution beats fill perfection.**
19. You'd happily buy exactly where your long gets stopped. Verdict? **Stop architecture broken; that's an entry, not a stop.**
20. What anchors a valid target? **Structure: opposing S/R / First Trouble Area, never a box dragged into thin air.**
21. Why keep only $30,000 on an exchange for a $10,000 standard position? **Reduce exchange counterparty risk; conservative leverage lets 70% stay in cold storage.**
22. Exchange A freezes mid-cascade. What preparation helps? **Capital split across at least two reputable exchanges; hedge on B.**
23. Name the fastest blow-up besides getting hacked. **Revenge trading.**
24. Proper "press the edge" order? **Frequency first (take every valid occurrence); moderate size increases only if edge is crystal clear.**
25. Enter for Reason A, exit for unrelated Reason Z: why flawed? **No logical bridge between premise and invalidation (Proximity Rule).**

## Practical exercises: marking guidance
**Exercise 1, Position Sizing & R-Matrix calculator** (5 historical setups). Check per row:
- Setup name and regime bucket filled (e.g. HTF Support Reclaim — Range).
- Thesis written as "I am entering because X; proven wrong at price Y because Z", with Y linked to X (Proximity Rule).
- Eye test Y/N answered honestly; a "N" should mean the setup is skipped or the stop moved.
- Notional = Equity × Risk% / Stop%: recompute in Python; risk % consistent with the tier table.
- R from distance to FTA target; breakeven WR = 1/(1+R). Flag targets not tied to structure.
Pass: all 5 rows complete, formulas correct, every target structural. The learner builds the sheet themselves; ask them to paste rows as text, and never ask for exchange logins or account access.
**Exercise 2, 30-trade Set and Forget audit.** This takes weeks: set it as homework after Lesson 5 and check progress each session; give interim feedback at fewer trades but only draw the conclusion at 30. Check: 30 trades logged; Column A (managed) and B (original stop and FTA target) both in R; net R of each summed correctly. Interpret: A > B → management (proper Evolving R near targets) adds EV; A < B → management bleeds expectancy; recommend Set and Forget plus Evolving R only near targets. Ask which management habit (BE stops, early profits) cost the most R.
