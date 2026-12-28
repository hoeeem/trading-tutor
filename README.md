# Trading Tutor

A free, self-paced trading course you can read on GitHub, or run with an AI assistant as a personal tutor.

It takes you from complete beginner to a full process: risk, charts, levels, entries, trade management, a few complete strategies, and a journal. There are 19 modules, in order. Each chart module has the lessons, a placement guide, quizzes, and a tutor playbook. Module 19 is a private trading journal you keep in your own workspace.

The chart modules are based on CryptoCred's Technical Analysis Series, with extra teaching notes, worked examples, and quizzes added for tutoring. Credit for the original lectures stays with those sources.

## Who this is for

- People who have never placed a trade and want a clear starting point
- Traders who already know some chart terms and want the missing pieces in order
- Anyone who wants an AI tutor that teaches one lesson at a time and quizzes them

You do not need an account, a paid course, or a broker connection to study the material.

## Two ways to use it

### Read it on the course site

The `site/` folder builds a static reader for all 19 modules. After GitHub Pages is enabled, it is published from `main`. You can also run it locally:

```bash
cd site
npm install
npm run dev
```

The reader loads lesson text from `curriculum/` at build time. Marking a module complete is stored in the browser only.

### Read it on GitHub

1. Start at [Module 01: Risk Management](curriculum/01-risk-management/README.md).
2. Read `course.md` in that folder.
3. After each lesson, try the matching mini quiz in `quiz.md`.
4. When the module exam is done, use the Next link and continue.

Each module README lists prerequisites, who the module is for, and links to every file.

### Run it with an AI tutor

Open this repository in Cursor, Claude Code, or Codex. The tutor instructions in [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md) tell the assistant to:

- run a short placement
- teach one lesson at a time
- ask check questions
- quiz you after each lesson
- save progress in a local `progress.md`
- move you from Module 01 through Module 19

Setup notes for each tool, including web chat, are in [docs/HOW-TO-USE-WITH-AI.md](docs/HOW-TO-USE-WITH-AI.md).

A first message that works:

```text
Start the trading course. I am a beginner. Teach me one lesson at a time and quiz me.
```

## Curriculum roadmap

| Phase | Module | What it covers |
| --- | --- | --- |
| 1. Survival and Foundations | [01 Risk Management](curriculum/01-risk-management/README.md) | Survival, stops, position sizing, R, drawdowns, leverage |
| 1. Survival and Foundations | [02 Candlestick Charts](curriculum/02-candlestick-charts/README.md) | Candle anatomy, OHLC, closes, core patterns |
| 1. Survival and Foundations | [03 Market Structure](curriculum/03-market-structure/README.md) | Swing highs and lows, structure breaks, three setups |
| 1. Survival and Foundations | [04 Multi-Timeframe Analysis](curriculum/04-multi-timeframe-analysis/README.md) | Dominant trend, level timing, top-down refinement |
| 1. Survival and Foundations | [05 Top-Down Approach](curriculum/05-top-down-approach/README.md) | Higher-timeframe context down to execution |
| 2. Key Levels and Price Action | [06 Horizontal Support and Resistance](curriculum/06-horizontal-support-resistance/README.md) | Finding levels, trading rules, Clean Double Close |
| 2. Key Levels and Price Action | [07 Diagonal Trendlines](curriculum/07-diagonal-trendlines/README.md) | Drawing and judging trendlines |
| 2. Key Levels and Price Action | [08 Breakouts vs Retests](curriculum/08-breakouts-vs-retests/README.md) | When to enter on the break, when to wait |
| 2. Key Levels and Price Action | [09 Candlestick Retests and SFPs](curriculum/09-candlestick-retests-sfp/README.md) | Candle highs and lows, SFPs, failed breaks |
| 2. Key Levels and Price Action | [10 Market Microstructure](curriculum/10-market-microstructure/README.md) | Orders, liquidity, stop hunts, liquidations |
| 3. Patterns, Failures and Traps | [11 Pattern Failure](curriculum/11-pattern-failure/README.md) | Failed patterns, trapped traders, filters |
| 3. Patterns, Failures and Traps | [12 Overthrow for Stop Losses](curriculum/12-overthrow-stop-losses/README.md) | Stops after a false break back inside a level |
| 3. Patterns, Failures and Traps | [13 First Trouble Area](curriculum/13-first-trouble-area/README.md) | Nearest opposing level for targets and management |
| 4. Entries and Trade Management | [14 Entry Triggers](curriculum/14-entry-triggers/README.md) | Six ways to get into a trade, and how to combine them |
| 4. Entries and Trade Management | [15 Trade Management](curriculum/15-trade-management/README.md) | What to do between entry and exit |
| 5. Indicators and Complete Strategies | [16 RSI](curriculum/16-rsi/README.md) | RSI extremes, midpoint, divergences, failure swings |
| 5. Indicators and Complete Strategies | [17 Ichimoku Cloud](curriculum/17-ichimoku-cloud/README.md) | The five lines, the cloud, four reading checks |
| 5. Indicators and Complete Strategies | [18 Daily Open Strategy](curriculum/18-daily-open-strategy/README.md) | The 00:00 UTC daily open with bias and a nearby level |
| 6. Journaling and Review | [19 Trading Journal and Memory](curriculum/19-trading-journal/README.md) | Your own rules, trade log, reviews, and lessons |

The order follows the source lessons. Later modules assume earlier ones. Each module README lists the exact prerequisites.

## What is in the repository

- `curriculum/`: the 19 modules
- `site/`: static course reader for GitHub Pages
- `AGENTS.md` and `CLAUDE.md`: tutor instructions for coding agents
- `.cursor/skills/`: Cursor skills, including a master `trading-tutor` router
- `docs/HOW-TO-USE-WITH-AI.md`: setup for Cursor, Claude Code, Codex, and web chat
- `docs/social-preview.png`: 1200x630 image for GitHub social preview
- `progress.example.md`: the progress file template

Copy `progress.example.md` to `progress.md` if you want a blank file. `progress.md` stays on your machine and is gitignored.

## Licence

MIT. See [LICENSE](LICENSE).
