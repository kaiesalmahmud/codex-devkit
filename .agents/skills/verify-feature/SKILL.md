---
name: verify-feature
description: Verify a completed feature against its intended behavior and report evidence, regressions and remaining gaps. Use for feature acceptance or pre-release checks.
---

Read the request, current diff, relevant code and any relevant roadmap or acceptance criteria. Identify the intended user outcome and map each acceptance criterion to a concrete check. If criteria are missing, state the behavior inferred from the request.

Discover commands in README.md, manifests and CI. Run focused tests first, then applicable build, lint and broader regression checks. Exercise the actual flow with disposable local data when possible. Check a boundary or failure case and recovery. For a UI, inspect narrow and wide layouts, keyboard interaction and visible errors. For an API or CLI, check invalid input and observable output or exit status.

Use safe test environments. Avoid live charges, messages or changes to production data. Distinguish an unavailable environment from a product failure. If asked to fix issues, reproduce them, add regression coverage where practical and rerun affected checks.

Report each criterion as passed, failed or unverified with evidence. Include commands, reproduction steps for failures and any remaining risk. Do not claim manual checks from code inspection alone. Only mark roadmap items complete when supported by evidence and within the requested scope.
