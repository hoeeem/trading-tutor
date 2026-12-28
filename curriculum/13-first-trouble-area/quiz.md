# First Trouble Area (FTA) quizzes and exam
Delivery: one question per turn; don't reveal the answer until they reply; mark it, explain in 1–2 sentences using the tutor-playbook.md misconception script (M-number), save progress after every answer (playbook format). All maths in Python first (fta_calc.py, or the course formula sheet if it is missing); recompute if the learner's inputs differ. Prices are historical examples; extra numbers are EXAMPLE. Maths-anxious learners may talk through steps; mark method + answer. Mini quizzes are **[Tutor]** material; final exam Q1–Q4 are the course's own mastery questions, adapted; the rest are [Tutor] questions on L1–L5.
## Marking rules
- Numbers: accept equivalent forms and sensible rounding (8.33R ≈ "about 8.3R"; 4.67R ≈ "about 4.7R").
- Ambiguous answers: one clarifying question before marking. Multi-part questions: 1 mark only if every part is right, 0.5 if at least half. Concept answers: mark the bolded key idea, not wording. Score first attempts only.
- **Pass marks:** mini quiz 4/5; final exam 20/25 (80%) **and** must-pass core Q1 (Two FTAs) and Q3 (Graveyard) both right.
- **Retake rule (mini quiz):** below 4/5, reteach each missed concept (one turn each, new picture/example), then retest only the missed questions with fresh numbers (playbook generators) or reworded concept questions; log `L3: 3/5 → retake 2/2`. Miss again → reteach once more differently and retest once; then move on keeping the weak spot. Never block more than twice.
- **Failed exam:** list missed questions by lesson and M-number; targeted review session (one concept + fresh generator problem per missed area); then retake only the missed questions with fresh numbers/rewording plus 5 fresh mixed questions; log `FE:17/25,FE2:..`. FE2 pass: ≥80% of questions asked and the Q1/Q3 equivalents right.
- **Half-finished:** the file records `FE:9/12@Q13`; resume at the next unanswered question without re-asking answered ones and without the opening revisit (do it after).

## Mini quizzes (answers in bold)
### L1
1. Define FTA. **The nearest reasonable S/R in the path of price where a move is likely to meet friction, stall or reverse.**
2. In a short, where is the FTA? **The nearest reasonable support underfoot.**
3. Why do arbitrary 2R/3R targets fail? **The market doesn't know or care about your entry or desired R; targets should come from opposing structure.** (M2)
4. Bought support: what governs exit/management? **The opposing structure, resistance (symmetry of entry and exit).**
5. Name the three roles of FTA. **Profit taking, trade management, trade entry.** (M1)
### L2
1. Sold Weekly resistance: where's the TP FTA? **Nearest reasonable Weekly support.**
2. In the historical ETH example, long from $216 Daily support: TP? **The $230 Daily S/R-flip resistance.**
3. How does a resting TP order help mid-trade? **Protects against greed/FOMO pulling it at the top.**
4. Short Weekly resistance; close fully at a 15m support $15 below? **No: trading crumbs; a working Weekly level breaks minor levels.** (M3)
5. "FTA makes swing trading impossible." What's the confusion? **It mixes up the management FTA with the TP FTA.** (M5)
### L3
1. Weekly long: timeframe and job of FTA #1 and FTA #2? **#1 Daily (one lower), management checkpoint; #2 Weekly, take profit.** (M5)
2. Why must price break FTA #1 for a valid Weekly thesis? **A genuine Weekly move must overcome intermediate Daily resistance; failure = HTF precedence not asserting itself.**
3. Price stalls at FTA #1 (like BCH's 3-week stall). Two responses? **Aggressive: close early in profit; conservative: hold and stomach a retest of entry.** (M7)
4. FTA #1 breaks and flips. Three options? **Trail stop behind the broken FTA, compound on the flip, or do nothing (context-dependent).** (M8)
5. EXAMPLE: long 100, stop 92; FTA #1 at 120 breaks; stop trailed to 118. Profit locked in R? **+2.25R** ((118−100)/8).
### L4
1. When use a break of FTA for entry? **When trading directly at the HTF level is unfavourable: beaten-up level, liquidity void below, or mid-range chop.**
2. In the historical BTC example, entry level and why? **Long on a break of the $6,300 Daily FTA instead of buying $6,000 Weekly support that had been tested too often.**
3. Entry FTA distance vs management FTA distance? **Entry FTA close to the HTF level; management FTA further (near mid-range).** (M10)
4. What's the trade-off? **Higher probability/confirmation for a worse entry price.** (M9)
5. EXAMPLE: level 6,000, entry FTA 6,300, target 7,000. Share of the move given up? **300 of 1,000 = 30%.**
### L5
1. Level visible on 1H, 4H and Daily, not Weekly. Classification? **Daily.** (M11)
2. Weekly idea: management FTA and entry FTA timeframes? **Management: interim Daily (or nearby Weekly); entry: break of nearby Daily or 4H.**
3. State the First-Test-Best-Test rule. **Trading a fresh HTF level with the management FTA not yet broken, be prepared to stomach a retest of entry.** (M6)
4. Step 3 of the Graveyard? **Price fails to break the LTF FTA and bounces back to retest the HTF entry, hitting the breakeven stop.**
5. The fix? **Don't move to breakeven on the first reaction; wait until the management FTA breaks before trailing.**

## Final mastery exam (25)
1. (core; source Q1) Explain "Two FTAs at Work" in a Weekly swing trade: timeframes and purpose of each. **FTA #1 (management) = first significant intermediate obstacle, usually on the Daily, used to gauge whether the trade is working and generate management signals; FTA #2 (TP) = nearest reasonable opposing Weekly structure, the final exit.**
2. (source Q2) Long from Weekly support to Weekly resistance; price stalls at Daily FTA #1. What does it tell you, and the two responses? **Weakness / not ready to expand; aggressive: close early at the Daily FTA in profit; conservative: hold but be ready to stomach a full retest of the Weekly entry.**
3. (core; source Q3) The four Graveyard steps and why breakeven before FTA #1 breaks is fatal. **(1) Enter at a fresh HTF level; (2) initial favourable move, stop moved to BE before the LTF FTA breaks; (3) price bounces off the LTF FTA and retests entry, stopping you at BE (you buy resistance / sell support); (4) the level holds, price smashes the FTA and the macro move happens without you.**
4. (source Q4) When to use break-of-FTA entry, and its trade-off? **When the HTF level is unfavourable (beaten-up, e.g. BTC $6,000 historical; mid-range chop); demand a break of the nearby FTA (e.g. $6,300); trade-off: confirmation and higher probability for a worse price.**
5. Explain the symmetry of entry and exit, and why it rules out a 3R box dragged into empty space. **Enter at a structural turning point → exit/manage at the opposing one; the market doesn't know your entry or desired R.** (M2)
6. Name the three FTA roles and give the timeframe each uses for a Weekly idea. **TP: Weekly; management: interim Daily (or nearby Weekly); entry: break of nearby Daily/4H.** (M1)
7. Define FTA for a long and a short. **Nearest reasonable resistance overhead / support underfoot.**
8. Bought Daily support: TP FTA? **Nearest reasonable Daily resistance.**
9. What are "crumbs" and "mushroom clouds"? **Crumbs: closing an HTF trade at minor LTF levels; mushroom clouds: expecting HTF-sized moves from LTF levels. Match target size to entry timeframe.**
10. Daily trade idea: management FTA timeframe? **Interim 4H/1H.**
11. Level clear on 4H and Daily, invisible on Weekly. Class? **Daily.**
12. FTA #1 breaks and flips; you're +3R in a planned 5R trade. Is doing nothing fine? **No, complacent: trail the stop behind the broken FTA (or add on the flip).**
13. Same break but only +1R. Doing nothing? **Acceptable (context-dependent).**
14. Entry FTA vs management FTA: which sits closer to the HTF level and why? **Entry FTA close (don't give up half the move); management further (room to breathe).**
15. Historical BTC 8.7k–9.6k Weekly range: how did FTA-for-entry keep capital safe? **Wait for a break of 9.6k (target 10.5k+) or 8.7k (target 7.6k) instead of trading inside the chop.**
16. In the historical BCH/BTC Weekly example, why was the nearby pivot the management FTA rather than the target? **It offered almost no room for a swing; the true TP was the upper Weekly range high; the nearby pivot served as the checkpoint (it stalled for three weeks).** (M5)
17. Historical ETH example: long from the $216 Daily support. Where is the TP FTA and why there? **$230, the nearest Daily S/R-flip resistance, on the same timeframe as the idea.**
18. Why does a resting TP order matter psychologically? **It stops greed/FOMO pulling the target at the top of the move.**
19. What does "First-Test-Best-Test" mean, and what does it oblige you to accept? **A fresh HTF level usually reacts best on its first test; with the management FTA unbroken you must be ready to stomach a retest of entry.** (M6)
20. EXAMPLE: long 100, stop 90, target 130. Planned R, and open R at 125? **3R; +2.5R.**
21. EXAMPLE: long 100, stop 92; FTA #1 at 120 breaks and you trail to 118. R locked? **+2.25R.** (M8)
22. EXAMPLE: short 200, stop 206, target 150; LTF FTA 180. Planned R, and open R when price first touches 180? **8.33R; 3.33R.**
23. EXAMPLE: HTF support 50, entry FTA 53, target 65. Share of the move paid for confirmation? **3 of 15 = 20%.** (M9)
24. EXAMPLE: level 6,000 stop 5,800 target 7,000 vs FTA entry 6,300 stop 6,150. Planned R for each? **5R vs 4.67R.** (M9)
25. Long Daily idea at support 100. Levels overhead: 104 (15m), 108 (4H), 115 (Daily), 125 (Daily). Which is FTA #1 and FTA #2? **#1 = 108 (first interim 4H level before the target); #2 = 115 (nearest Daily resistance). 104 is a 15m level, too minor for a Daily idea.** (M5)
Fresh-numbers versions for retakes: Q20–Q22 via generator 3; Q23–Q24 gen 4; Q8/Q10/Q11/Q25 gens 1–2; concept Qs reworded with gen 5 scenarios.

## Exercise marking
- **Practical Exercise 1 (5 setups):** per setup: (a) entry at a genuine major support on Weekly/Daily; (b) FTA #2 on the same native timeframe; (c) FTA #1 one timeframe lower, between entry and FTA #2; (d) outcome at FTA #1 recorded: stall → did it revisit entry? break → exact swing point for the trail marked; (e) levels classified by highest visible timeframe. Pass = 5 setups with all items. Summarise how many stalls revisited entry (honesty > perfect pattern).
Marking is educational: comment on method against course rules; a live position is reviewed only under the playbook Chart review policy, never as a hold/close/move instruction.
