# Project instructions

Short, project-specific rules the agent reads every session. Keep this file under ~60 lines:
replace every `<...>` placeholder and delete sections you don't need.

## Project
- What it is: <one sentence, e.g. "FastAPI backend for the billing dashboard">
- Stack: <language / framework / database>
- Entry point: <e.g. app/main.py, src/index.ts>

## Commands
- Install: `<npm install | pip install -r requirements.txt>`
- Run (dev): `<npm run dev | uvicorn app.main:app --reload>`
- Test: `<npm test | pytest -q>`
- Lint / format: `<npm run lint | ruff check .>`

## Folder map
- `<src/>`: application code
- `<tests/>`: tests (mirror the source layout)
- `<scripts/>`: one-off and maintenance scripts
- Generated, never edit by hand: `<dist/, build/, *.lock>`

## Working rules
- Read only the files the task needs. Don't scan `node_modules/`, build output, lockfiles or logs.
- Make the smallest change that solves the task, and match the existing style.
- Add or update a test for every behavior change, and run the tests before saying "done".
- If a requirement is unclear, ask one short question instead of guessing.
- Explain what changed and why in 2-3 lines at the end.

## Never do
- Never read, print or commit `.env`, keys, certificates or credentials.
- Never run `rm -rf`, `git push --force`, `git reset --hard` or `git clean -fd`.
- Never change CI, deploy config or database migrations unless the task asks for it.
- Never add a new dependency without saying why.
