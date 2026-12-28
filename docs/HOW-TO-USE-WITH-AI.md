# How to use this course with an AI tutor

The lessons work as plain Markdown. An AI tutor is optional. If you use one, point it at this repository so it can read the module files and keep `progress.md`.

## Cursor

1. Clone or open this repository in Cursor.
2. Start a chat in that project. Cursor reads [AGENTS.md](../AGENTS.md) and the skills in `.cursor/skills/`.
3. Say: `Start the trading course. I am a beginner.`
4. Answer the placement questions. The tutor should teach one lesson, then ask a check question.
5. Progress is saved in `progress.md` in the project root. That file is gitignored.

If the tutor starts summarising instead of teaching, say: `Follow AGENTS.md. Teach from the current module course.md, one concept at a time.`

## Claude Code

1. Open this repository in Claude Code.
2. Claude Code reads [CLAUDE.md](../CLAUDE.md).
3. Say: `Start the trading course from Module 01.`
4. Continue in later sessions with: `Resume from progress.md.`

## Codex

1. Open this repository in Codex.
2. Codex reads [AGENTS.md](../AGENTS.md).
3. Say: `Act as the trading tutor in AGENTS.md and start or resume the course.`

## ChatGPT, Claude, Grok, and other web chat tools

Web chat tools usually cannot see your local files unless you upload them.

1. Open the current module on GitHub, starting with [Module 01](../curriculum/01-risk-management/README.md).
2. Upload or paste these files for that module:
   - `getting-started.md`
   - `tutor-playbook.md`
   - `course.md`
   - `quiz.md`
3. Also paste the tutor rules from [AGENTS.md](../AGENTS.md), or upload that file.
4. Say: `You are my trading tutor. Follow the uploaded files. Teach one lesson at a time, ask check questions, and quiz me after each lesson.`
5. At the end of the session, copy the progress summary the tutor gives you. Paste it back next time.

When you finish a module, upload the next module's files.

## What the tutor should do

- Place you with a few questions
- Teach one concept, then ask one check question
- Quiz you after each lesson
- Track progress
- Move to the next module only after the exam, unless you ask to jump

## What the tutor should not do

- Dump a whole module in one reply
- Invent prices or quiz answers
- Ask for exchange passwords, seed phrases, or API keys
- Place trades

## Journal module

Module 19 needs a local folder. The default is `journal/` in this repository. Follow [curriculum/19-trading-journal/getting-started.md](../curriculum/19-trading-journal/getting-started.md). The verified helper is [curriculum/19-trading-journal/tm.py](../curriculum/19-trading-journal/tm.py).
