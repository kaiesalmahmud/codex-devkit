---
name: project-audit
description: Assess an existing project or subsystem and prioritize evidence-backed improvements before making changes. Use for a project health review, inherited codebase, improvement roadmap or release readiness assessment. Use verify-feature for one finished feature and code-review for a specific diff.
---

# Project audit

Start with the question the owner needs answered. If the goal is broad, trace the most important user journey and explain the scope you sampled. In a monorepo, distinguish the target package from shared infrastructure. If the repository is only a starter, say what is missing and suggest planning the first outcome instead of inventing defects.

## Establish a baseline

- Read applicable repository instructions, README, current branch, working tree, relevant specs and decision records. Distinguish committed behavior, local edits, planned work and production observations. Keep private data out of the report.
- Inspect actual entry points, manifests, tests, build scripts and release workflows. Identify source files versus generated output. Trace an input through the system to an observable result, including what happens on failure.
- Default to read-only analysis and a report in chat. Respect narrower user constraints. Inspect commands before running them. Use existing non-mutating checks or a disposable isolated copy for checks that write files. Skip unsafe or unavailable checks and state what remains unknown. Do not install dependencies, regenerate tracked files, edit docs, create issues, commit, deploy or contact production as part of a read-only review.
- Separate any explicitly requested implementation from the assessment. Preserve the user's edits, public interfaces, data formats and documented build conventions.

## Inspect what matters

For a broad review, consider these areas. Focus on concrete consequences. Mention material gaps in coverage rather than filling a checklist with speculation.

- **Behavior and product fit.** Compare the primary flow with documented promises. Check boundary values, invalid input, empty states, persistence, migration and recovery. Distinguish a feature request from broken behavior.
- **Structure and maintainability.** Trace responsibilities and changes across modules. Point to a specific failure or maintenance cost before proposing a new abstraction.
- **Experience and accessibility.** Check feedback, keyboard access, labels, focus, small screens and error recovery when applicable. Separate code inspection from observed browser behavior.
- **Scientific or numerical work.** Check units, dimensions, valid ranges, normalization, reference data and tolerances. Use a small independent calculation or known limiting case. Record expected and observed values. A saved snapshot alone cannot establish scientific correctness.
- **Performance and reliability.** Identify actual input sizes, repeated work and resource limits. Label unmeasured bottlenecks as hypotheses and propose a reproducible measurement.
- **Tests, documentation and release.** Compare documented commands to CI. Check coverage of the main flow, data compatibility, generated artifacts, environment assumptions and rollback. Look for discrepancies between source and shipped behavior.

## Return a decision the owner can act on

Lead with the most consequential verified finding, or state that no defect was confirmed within scope. Summarize what works and what must be preserved. For each prioritized finding include:

- Evidence with a file and line or symbol, reproduction or check, expected result and actual result. Label hypotheses separately.
- User impact, urgency, estimated effort and regression risk with a brief reason. Explain the order using impact, confidence and dependencies.
- The smallest useful change and a repeatable acceptance check that would catch a regression.

Group next steps into Now, Next and Later only where useful. Recommend one first action. Name checks run, skipped areas and limitations. If nothing needs fixing, suggest the most valuable remaining verification. Never claim tests passed from reading their source.
