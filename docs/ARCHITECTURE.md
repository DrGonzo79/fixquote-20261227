# Architecture

The prototype uses a Next.js 16 App Router static frontend and a separate FastAPI domain service. `data/demo.json` is the explicit fictional fixture; TypeScript and Python implement the same deterministic score/quote rules. GitHub Pages serves `out/`; it does not host FastAPI.

Production path: GitHub App (least-privilege, short-lived checkout) → isolated scan worker → normalized findings store → quote engine → reviewer approval → signed commit receipt. Never execute repository code on the control plane. Sandboxed workers get no long-lived secrets or outbound network by default. Observability: scan duration/failures, tool versions, false-positive overrides, quote variance, approval conversion, fix success, and re-scan regressions. Retention and deletion controls are mandatory.
