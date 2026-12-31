# GitHub Issues

Use GitHub Issues for this project's specifications and implementation tickets. Keep [the roadmap](../ROADMAP.md) as a summary with links to the issues.

## First use in a new repository

1. Read `git remote get-url origin` and verify the owner and project with `gh repo view --json nameWithOwner,hasIssuesEnabled` or the GitHub connector. Use the new project's own repository. Never fall back to the starter, a fork's upstream or the plugin author. If the destination is ambiguous or unavailable, keep drafts local and explain the blocker.
2. Before publishing or triaging, list existing labels with `gh label list --repo OWNER/REPO --limit 100`. Compare with [the five defaults](triage-labels.md). Create only missing ones using `gh label create NAME --repo OWNER/REPO --color HEX --description "DESCRIPTION"` or equivalent GitHub API operations. Preserve existing labels. If permissions prevent creation, report which are missing.
3. Prefer an authenticated GitHub connector or CLI. If the CLI needs authentication, use `gh auth login` in a terminal. Never store credentials in the project.

## Working with tickets

Replace OWNER/REPO with the verified destination and pass it explicitly to each command.

- Publish a spec as a parent issue. Search for related open issues first. Use `gh issue create --repo OWNER/REPO --title "Title" --body-file PATH`.
- Create one issue per implementation ticket. Link each to the spec using `--parent NUMBER` and record dependencies with `--blocked-by NUMBER`. If unavailable, include `Part of #N` and `Blocked by: #N` in the body.
- Read the full conversation with `gh issue view NUMBER --repo OWNER/REPO --comments`. List open issues with `gh issue list --repo OWNER/REPO --state open`. Check open blockers before claiming work.
- Use `gh issue edit` to change labels. Add the resolution with `gh issue comment` before closing a ticket. When using the connector, perform the equivalent operations.

**PRs as a request surface: no.**

## Wayfinder

Use a parent issue for the map and one child issue per question. Record type, dependencies and claim status in each child. Pick the lowest-numbered open, unclaimed ticket with no open blockers. Claim it before starting, post the answer, close it and link the outcome in the map's Decisions so far section.
