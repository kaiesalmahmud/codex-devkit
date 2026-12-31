# From idea to deployment with Codex

Already have a codebase? Follow the [existing project guide](EXISTING_PROJECTS.md) to add the skills, audit the current behavior and verify an incremental change.

Follow **StudyFlow**, a web app for students tracking assignments, through its first release. Replace the example with your own idea. Each code block is a prompt to paste into Codex, one at a time. Run a prompt only when you want the action it describes.

[Start](#1-create-a-project) · [Design](#4-try-a-prototype) · [GitHub issues](#6-publish-the-specification) · [Build](#8-implement-one-ticket) · [Deploy](#10-deploy-the-first-release) · [Skills cheat sheet](#skills-cheat-sheet)

**Short route for a small site** — Create the project, plan one outcome, build a demo, verify it and deploy. You can skip formal tickets and use the [local skills](SKILLS.md) without Matt Pocock's plugin.

**Full route for an app** — Work through steps 1–7 once for the release, repeat 8–9 per ticket, then deploy and maintain it. Use the checkpoints to decide when to move on.

## Follow along in Codex

After opening a new project copy, use [Project Guide](../.agents/skills/project-guide/SKILL.md) to work through this walkthrough conversationally. Pick any starting point.

| Goal | Paste into Codex |
| --- | --- |
| Start from an idea | `$project-guide I want to help students track deadlines. Ask one question at a time and recommend a skill when it helps.` |
| Improve an existing app | `$project-guide Review how StudyFlow preserves deadlines after reload and recommend the first improvement. Read only.` |
| Resume work | `$project-guide Check the roadmap and current branch. What have we verified and what should we do next?` |
| Skip ahead | `$project-guide Start at phase 10. Review deployment readiness without publishing anything.` |
| Choose a skill | `$project-guide I have a spec but no tickets. Recommend one skill and explain what it will change. Advice only.` |

Reply in plain language as you go. Ask for a resume prompt before switching chats, especially if your decisions are still only in the conversation.

## 1. Create a project

1. On the [starter repository](https://github.com/kaiesalmahmud/codex-project-starter), select **Use this template → Create a new repository**. For this example, choose `studyflow` and keep it private while experimenting.
2. In GitHub Desktop, select **File → Clone repository**, choose the new repository and click **Clone**.
3. Open the new folder in Codex. Type `$` to see available skills. The four local skills come with the files. Matt's plugin is installed per Codex profile. See [setup instructions](SKILLS.md) on a new machine.
4. Run the following in the new project's Codex chat. This can create missing GitHub labels.

```text
Read AGENTS.md and docs/agents/issue-tracker.md. Verify that origin
and the authenticated GitHub account point to my new studyflow project.
If this is the starter repository, stop. Check that Issues is enabled
and initialize only missing default triage labels in the new project.
Show me the target repository and available skills. Don't open issues
or build the app yet.
```

**Check** — The owner and project are correct and the [five labels](agents/triage-labels.md) are available. If GitHub CLI needs a login, run `gh auth login` in a terminal.

## 2. Define the first release

```text
$project-kickoff I want to build StudyFlow for students who lose
track of deadlines across courses. I might charge for it later.
Ask one question at a time. Recommend the smallest useful release,
explain costs in plain English and fill in the planning documents.
Keep this local. Plan only for now.
```

**Check** — Read [Product](PRODUCT.md) and [Roadmap](ROADMAP.md). You should be able to describe one useful demo. For example, a student adds an assignment, reloads the page and sees its deadline. Calendar sync and subscriptions can wait.

## 3. Resolve the tricky cases

```text
$grill-with-docs Challenge the StudyFlow plan. Ask about overdue
assignments, time zones, course deletion and who can see each task.
Give a recommendation with each question. Record agreed terms and
decisions as we go. Keep unresolved choices visible.
```

**Check** — Turn answers into testable rules. For example, archiving a course preserves its assignments, and overdue work stays visible until completed. Use the [decision log](DECISIONS.md) to find the rationale.

## 4. Try a prototype

```text
Suggest three layouts for a student with ten upcoming assignments.
Show how each works on a phone and a laptop. Explain which makes
the next deadline easiest to spot. Let me choose before coding.
```

```text
$prototype Build a disposable interactive mockup of the chosen
dashboard with realistic sample data. Let me add and complete a task
in the browser. Keep the experiment separate from production code.
Use no real accounts, paid services or database.
```

**Check** — Try the flow yourself. Can you tell what's due next? Ask for changes, then save the chosen layout, empty states and error behavior in [Design](DESIGN.md).

## 5. Choose the technology

```text
Review the requirements and prototype. Compare a simple local app
with a hosted app that syncs across devices. Consider Next.js,
Supabase and Vercel for the hosted version. Explain recurring costs,
data access, maintenance and deployment. Record the chosen approach
in docs/ARCHITECTURE.md. Don't provision services yet.
```

**Check** — [Architecture](ARCHITECTURE.md) should explain where data lives, who can access it and how you will run the app. Use `$research` for a specific uncertainty, such as a hosting limit. The deployment example below assumes the hosted version.

## 6. Publish the specification

**GitHub action** — The next two steps publish content to people who can access the repository. Review the plan for sensitive information first. For a local draft, ask Codex to write Markdown only and skip the publishing skills.

```text
$to-spec Turn the agreed MVP into a parent issue in the verified
StudyFlow repository. Include the main journey, acceptance criteria,
constraints and exclusions. Check for duplicates and return the URL.
```

**Check** — Open the issue and compare it with your plan. Use the real issue numbers from GitHub in every later prompt. `#1` and `#2` below are examples.

## 7. Create and organize tickets

```text
$to-tickets Split issue #1 into small end-to-end tickets in this
repository. Include acceptance checks, link each ticket to its parent
and record dependencies. Return the issue links in build order.
```

```text
$triage Review the new implementation issues. Apply our configured
labels, flag unanswered questions and recommend the first unblocked
ticket. Keep pull requests out of triage.
```

| Example ticket | What you can demonstrate | Depends on |
| --- | --- | --- |
| #2 | A student signs in and sees an empty dashboard | None |
| #3 | A student saves an assignment and sees it after reload | #2 |
| #4 | A student marks work complete and can undo it | #3 |
| #5 | A student sees upcoming deadlines in date order | #3 |

**Check** — Pick one unblocked ticket with an observable result. Keep [Roadmap](ROADMAP.md) as a short summary with links to the issues.

## 8. Implement one ticket

Matt's `$implement` can commit to the current branch. Create the feature branch first. If planning files are still uncommitted, review and save them separately before switching branches.

```text
Check the working tree and preserve my changes. From the latest main,
create and switch to feature/2-sign-in. Confirm the branch and the
title of issue #2 before writing code.
```

```text
$implement Complete issue #2 on this feature branch. Follow the
parent spec, use test-driven development and run the app locally.
Document verified setup, run and test commands in the README.
Keep commits on this branch. Don't push, merge or deploy.
```

**Check** — Ask Codex for the local URL and try the feature. Use `$tdd` directly for a focused test-first change. For parallel work later, give independent tickets separate branches and worktrees, then test the combined result.

## 9. Verify, review and merge

```text
$verify-feature Check issue #2 against its acceptance criteria.
Run tests and the production build. Try sign-in, failed sign-in,
sign-out and keyboard navigation on narrow and wide screens where
possible. Report passed, failed and unverified checks with evidence.
```

For significant changes, request a separate review.

```text
$code-review Compare this branch with main and issue #2. Prioritize
access control, regressions and missing tests. Report findings first.
```

Fix failures and repeat the affected checks. When ready to share the branch, use the following prompt. The explicit push and pull request instructions publish your work.

```text
Use $pr to draft a pull request description with the changes,
test evidence, limitations and a link to issue #2. Push the feature
branch and open a pull request against main. Return the URL and
leave it open for review.
```

Inspect the diff, automated checks and preview if available. Once satisfied, merge on GitHub or send this prompt. **After production hosting is connected, merging can release the change.**

```text
Merge the reviewed pull request if its checks pass. Confirm the issue
is resolved, sync local main without discarding work and update the
roadmap. Tell me which unblocked ticket comes next.
```

Repeat steps 8–9 until the first release works end to end.

## 10. Deploy the first release

This example uses a Next.js website with Supabase and Vercel. For a different stack, ask Codex to adapt these steps to [Architecture](ARCHITECTURE.md).

```text
Check production readiness. Run the full test suite and production
build. Review authorization, database migrations, auth redirects,
environment variables, error handling and recovery. Write
docs/DEPLOYMENT.md with exact setup, verification and rollback steps.
Flag any costs or blockers. Don't publish yet.
```

1. **Prepare data.** If the app needs [Supabase](https://supabase.com/docs), create a project, review and apply migrations to the intended database, then test that two disposable accounts cannot read each other's assignments.
2. **Configure secrets.** Follow the app's documented variables. Keep placeholders in `.env.example` and local values in ignored `.env.local`. Enter production values in the hosting dashboard. Keep privileged keys server-side.
3. **Connect hosting.** In [Vercel](https://vercel.com/docs/deployments/git), import the new GitHub repository. Confirm the project root, build settings, production branch and environment variables. Review costs and access before selecting **Deploy**.
4. **Check the live URL.** Configure the actual site URL and allowed authentication redirects in the auth provider. Try the published app in a signed-out browser window.
5. **Verify the release.** Substitute the real URL below. If a critical check fails, follow the documented rollback procedure and verify recovery.

```text
$verify-feature Smoke-test https://YOUR-DEPLOYMENT-URL with disposable
test data. Verify sign-in, creating an assignment, persistence after
reload, completing it and signing out. Avoid real emails or charges.
Report any differences from local behavior and any checks you couldn't run.
```

**Check** — Save the live URL and deployed commit in the project documentation. Confirm the example journey works before inviting users.

## 11. Automate future releases

```text
Set up GitHub Actions for pull requests using this project's package
manager and verified commands. Run lint, type checks, tests and a
production build where applicable. Document how to inspect failures
and recommend which checks to require before merging.
```

With [Vercel's GitHub integration](https://vercel.com/docs/git/vercel-for-github) configured, review branch previews before merging to the production branch. Keep preview data separate from production. Test the workflow with a small change and check the live site after release.

## 12. Maintain the project and start fresh chats

Use a separate conversation for a new feature or investigation. Include the issue link, branch and expected outcome. Choose the prompt that fits.

```text
$diagnosing-bugs Completed assignments sometimes reappear after a
refresh. Reproduce the problem and explain the cause before editing.
```

```text
$improve-codebase-architecture Identify the parts of assignment
management that are hardest to change. Rank improvements by benefit
and effort. Keep this review read-only.
```

```text
$retro Review this release. Which repeated mistakes could we prevent
with a test, a documentation update or a change to AGENTS.md?
Separate project-specific ideas from reusable template improvements.
```

```text
$handoff Prepare a handoff for the next session. Include the current
branch, issue links, decisions, tests run, open risks and next action.
Tell me where to find the handoff.
```

## Skills cheat sheet

Type `$` in Codex to select a skill. **Local** skills ship with the template. All other entries below come from [Matt Pocock's plugin](https://github.com/mattpocock/skills). See [Skills](SKILLS.md) for installation and troubleshooting.

| When you want to… | Use | Expected result |
| --- | --- | --- |
| Find the next step | `$project-guide` **Local** | Current phase, skill recommendation and checkpoint |
| Identify improvements | `$project-audit` **Local** | Prioritized findings with evidence and regression checks |
| Start a project | `$project-kickoff` **Local** | Scope, project docs and first demo |
| Explore an idea | `$grill-me` | Questions that test assumptions |
| Refine a feature | `$grill-with-docs` | Agreed terms and documented decisions |
| Investigate a technical choice | `$research` | Findings with sources saved in the repo |
| Try an interaction | `$prototype` | Disposable experiment |
| Publish requirements | `$to-spec` | Parent GitHub issue |
| Split a spec | `$to-tickets` | Linked GitHub tickets and dependencies |
| Organize issues | `$triage` | Issue labels and next actions |
| Build a ticket | `$implement` | Tested changes and local commits |
| Build test-first | `$tdd` | One failing test, then a passing implementation |
| Verify behavior | `$verify-feature` **Local** | Evidence and gaps by acceptance criterion |
| Diagnose a defect | `$diagnosing-bugs` | Reproduction and cause investigation |
| Review a branch | `$code-review` | Findings against standards and requirements |
| Describe a pull request | `$pr` | Draft PR body |
| Review architecture | `$improve-codebase-architecture` | Proposed design improvements |
| Continue in a fresh chat | `$handoff` | Context for the next session |
| Improve your process | `$retro` | Lessons from the session |

[Back to the start](#1-create-a-project) · [Project README](../README.md)
