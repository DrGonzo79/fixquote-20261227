# Product plan

## ICP and JTBD
Non-technical owner of a small, live AI-built SaaS with customer or payment data. “Before I ship or hire a fixer, tell me which risks are real, what order to fix them, and whether the quote is fair.”

## MVP and data model
Repository consent, commit SHA, scan receipt, normalized finding, severity/evidence, owner-language impact, fix minutes/tokens/dollars, approval state, re-scan result. MVP: deterministic rules plus human review; no autonomous production edits.

## AI/model strategy
Use established static analyzers and policy checks as evidence. An LLM may translate or cluster findings, never create severity without a traceable rule, file reference, and reviewer override. Log model/prompt version and confidence.

## Economics and validation
Start with report ladder: $0 scorecard → $299 review → $499–$1,500 fix pack → $29/app/month. Recruit 20 repository owners from relevant communities; success is ≥5 review purchases, ≥2 fix-pack approvals, median owner prioritization under 10 minutes, and <10% confirmed critical false positives. Kill or narrow after 20 scans if fewer than two paid reviews.

## Moat, risks, roadmap
Moat is a longitudinal, outcome-labeled repair-price dataset—not the scanner. Risks: false assurance/liability, native platform bundling, hostile repositories, credential exposure, quote variance, and community bans. **30 days:** concierge audits and score schema. **60:** consented GitHub app, signed receipts, reviewer console. **90:** re-scan history, agency pilot, per-ship CTA. Security/legal review precedes automated fixing.
