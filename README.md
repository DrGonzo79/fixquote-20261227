# FixQuote

Interactive prototype of a repeatable security scorecard and repair-quote workflow for non-technical owners of AI-built apps.

## What works
- Inspect three fictional findings with evidence, impact, and a batched repair sequence.
- Add/remove findings from a demo fix pack.
- Toggle four security controls and calculate a deterministic 0–100 risk score, release blockers, repair dollars, and agent-token estimate.
- Validate bad input; exercise the same quote domain operation through FastAPI.
- Run Python integration and Playwright desktop/mobile tests; export under a GitHub Pages base path.

All repository names, findings, evidence, scores, quotes, and state are fictional/simulated. No repository is connected and this is not a security audit. Pages hosts only the frontend; Python is runnable/tested source and **not publicly deployed**.

## Verify
Requires Node `24.24.0`, Python `3.13`, and uv `0.13.15`.
```bash
npm ci && npm run typecheck && npm run test:e2e && npm run build
npm audit --audit-level=high
uv sync --frozen --directory api && uv run --directory api pytest
```

Derived from the public [IdeaBrowser Idea of the Day](https://www.ideabrowser.com/hub/ideas/today), December 27, 2026. See `research/notes.md` and `docs/`.
