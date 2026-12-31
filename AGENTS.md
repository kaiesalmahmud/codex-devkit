# Working in this repository

Read the README and the documents relevant to the task. The starter has no chosen stack. In a populated project, inspect the source, manifests and CI to confirm what actually runs.

## Starting or improving a project

- For guided progression, resuming a walkthrough or choosing the next skill, use [Project Guide](.agents/skills/project-guide/SKILL.md). For initial planning alone, use the [kickoff workflow](.agents/skills/project-kickoff/SKILL.md). Skip onboarding for a focused change or a question.
- For an existing codebase, preserve its conventions, build process and data contracts. Use [Project Audit](.agents/skills/project-audit/SKILL.md) for a read-only assessment. Keep findings in chat unless saving them is requested. See [existing project setup](docs/EXISTING_PROJECTS.md) for selective adoption.
- Build the smallest complete user flow that meets the request. Prefer existing tools and conventions. Explain significant new dependencies, paid services or maintenance costs.
- In a new project copy, replace the starter README instructions when the first implementation lands. Include verified prerequisites, configuration, run, build and test commands. Preserve working documentation in existing projects.

## Making changes

- Inspect the working tree first. Preserve unrelated edits and keep changes focused.
- Keep credentials and personal data out of source, fixtures, screenshots and logs. Document required variables with dummy values in an example file.
- For user interfaces, include accessible controls, clear feedback and recovery from errors. Check relevant screen sizes and keyboard access.
- Keep the [roadmap](docs/ROADMAP.md) aligned with delivered behavior. Record significant accepted tradeoffs in [decisions](docs/DECISIONS.md). Update other docs when their content changes.

## Agent skills

### Issue tracker

Use the current project's GitHub Issues for specs and tickets. Verify the target and initialize missing labels on first use as described in [issue tracking](docs/agents/issue-tracker.md).

### Triage labels

Use the five [default triage labels](docs/agents/triage-labels.md). Keep pull requests out of the triage queue.

### Domain docs

Use a single project glossary and architecture decision records following [domain documentation](docs/agents/domain.md).

## Verification

Use the project's documented checks. Add regression coverage for fixes where practical. For a completed feature, follow the [verification workflow](.agents/skills/verify-feature/SKILL.md). For documentation changes, check links and run `git diff --check`. Report what changed, what was tested and anything that remains unverified.
