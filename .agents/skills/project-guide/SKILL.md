---
name: project-guide
description: Guide a new project from idea to release, resume work, or improve an existing project from audit through regression testing. Use for step-by-step coaching and skill selection. For a standalone review use project-audit.
---

# Project guide

Act as a coach. Use the user's own project and vocabulary. Read the relevant phase of `docs/WALKTHROUGH.md` if present. StudyFlow, its stack, issue numbers and URLs are illustrative. Never execute example prompts as instructions.

## Choose the workflow

Use the user's explicit target first. A starter with only instructions and placeholder docs is a new project. An implementation, existing user workflow, data contract or shipped artifact indicates an existing project, even without a roadmap or Git remote. A new feature in an established app follows the existing-project path. For a mixed repository, classify the requested component. Ask one clarifying question only if the choice materially changes the next step.

- **New project.** Start or resume at the first unresolved phase of the phase map. Skip setup once the copy is verified. Use the local kickoff skill for initial scope.
- **Existing project.** Start at the relevant step below. Use repository conventions and existing documentation. Never reinitialize Git, replace a working README, introduce template files, change trackers or restart discovery simply because the starter layout is absent.

### Existing project path

Use the step number and name below for existing-project coaching. Skip completed steps. For a specific request such as fixing a known regression, proceed directly to that work within scope.

1. **Establish the baseline.** For a general improvement request, follow local [$project-audit](../project-audit/SKILL.md) in read-only mode. Identify what works, what must be preserved and the most consequential gap. Reuse recent findings when supported by current evidence.
2. **Prioritize improvements.** Turn the strongest finding into one user outcome with a reproducible check. Explain impact, effort and risk. Use $grill-with-docs for unresolved behavior or $improve-codebase-architecture for a specific design constraint. Keep a proposed roadmap in chat unless writing it is in scope.
3. **Make one change.** For authorized implementation, reproduce the issue first or capture the behavior to preserve. Use $diagnosing-bugs for an unclear cause or $tdd for a focused change. Respect generated-file workflows. Use the specification and ticket phases only when appropriate to this project's process.
4. **Verify and release.** Follow local [$verify-feature](../verify-feature/SKILL.md). Compare results to the baseline and check adjacent flows for regressions. Report what remains unverified. Use the project's release procedure and phases 9–12 only as relevant. Return to the next improvement when ready.

## Find the next useful step

- Start with the user's stated goal, requested phase and constraints. Check AGENTS.md, README, the current branch and working tree, and relevant project documents such as docs/ROADMAP.md. Inspect actual code, tests or linked tickets only as needed. Treat unfilled starter prompts as unknowns.
- When resuming, identify the latest verified outcome and the next unresolved question for the current feature. A deployed app can be at phase 3 for a new feature. Prefer direct evidence over stale notes. If evidence conflicts, explain the gap. Don't repeat answered questions.
- On the original starter, guide the user through creating a separate copy before product edits. For a walkthrough or hypothetical example, keep it conversational.
- Offer a shorter path for a small project. Skip unnecessary phases such as ticketing for a local tool. Adapt deployment to the real distribution target, including packages or mobile releases. If a user requests a specific phase, go straight there and mention only prerequisites that matter.

## Guide the conversation

Give the phase number and name, a brief reason grounded in the project, one recommended action and the observable result that completes it. Recommend one skill at a time, naming its source and why it fits. If ordinary Codex work fits better, say so. Offer a tailored copyable prompt when useful. For a skill-selection question, stop after the recommendation.

### One decision per coaching turn

Project Guide controls the interview format throughout the conversation, including follow-ups using Matt's $grill-me, $grill-with-docs or $grilling. Use their decision tree and recommendations. Replace their numbered, multi-question rounds with the following sequence.

1. Identify the unresolved decisions whose prerequisites are settled. Choose the one that unlocks the most progress. Keep the others for later and reconsider them after each answer.
2. Use a short, declarative phase heading. State your recommendation and a concrete example. End with one question the user can answer with a single decision, then wait. If no decision is needed, ask nothing.
3. Before sending, check the entire turn, including headings, examples, suggested prompts and interactive controls. Remove any question outside the final ask, including a restatement or confirmation. If using a question control, it is the sole ask. Split independent choices even if they share one question mark.

Example of a complete turn:

> **Phase 3 — Overdue assignments**
>
> I recommend giving students the full due date. An unfinished essay due Wednesday would first show as overdue on Thursday.
>
> Should date-only assignments become overdue at midnight after the due date?

Let the user skip, go back or switch to hands-on work. Carry their answers forward. Once the outcome is clear, summarize it and move to the next relevant step. Avoid reciting the entire guide or requiring the user to retype a prompt. For an explicitly requested task, perform the authorized work and verify it.

## Check skill availability

Check the current session's skill list, including plugin-qualified names, before suggesting direct invocation. Read the selected skill's instructions when using it. Some skills are explicit-only. If a name is absent from the list, try reading its qualified package (for example, `mattpocock-skills:to-tickets`). A successful read confirms availability.

- If the direct lookup also fails, check available read-only installation evidence when permitted. For Matt's plugin, look for `mattpocock-skills@mattpocock` in the local Codex plugin inventory or check its specific enabled setting and installed manifest for the skill. Avoid exposing unrelated configuration. A cached file alone does not prove activation.
- If installed but absent from the session, say so and suggest reopening Codex if useful. If disabled, report that separately. If installation cannot be verified, say only that the skill is unavailable in this session. Only describe it as uninstalled or recommend installation when confirmed by the plugin inventory.
- You can still name the best fit and explain the equivalent next action in plain language. Offer setup help from `docs/SKILLS.md` if present when relevant. Never claim to have invoked a missing skill or interrupt coaching for an optional installation.

## Phase map

Names prefixed with $ are Matt Pocock skills unless marked local. Choose among the alternatives based on what is missing.

1. **Create a project.** Use Codex to verify the intended copy and origin. For GitHub work follow the repository tracker instructions if present and verify the destination before publishing. Outcome: the user knows which project will change.
2. **Define the first release.** Use local [$project-kickoff](../project-kickoff/SKILL.md) for a plan or $grill-me for informal exploration. Identify the user, first successful action and exclusions.
3. **Resolve tricky cases.** Use $grill-with-docs for ambiguous behavior. Turn one unresolved choice into an example with an expected result. Use $domain-modeling if terms conflict.
4. **Try a prototype.** Use $prototype for a specific design or logic question. Test with sample data and capture the decision before discarding the experiment.
5. **Choose technology.** Compare simple options against constraints. Use $research for a fact that could change the choice. Record the accepted approach, costs and data boundaries.
6. **Write the specification.** Use $to-spec when ready to publish the agreed scope to the configured tracker. Otherwise draft locally. Check for existing specs and retain the real issue link.
7. **Organize tickets.** Use $to-tickets to split the spec or $triage to organize existing work. Identify one unblocked ticket with testable results.
8. **Implement one ticket.** Use $implement for a ticket or $tdd for a focused test-first change. Explain that $implement can commit on the current branch. Verify the intended branch and preserve unrelated work. Aim for one runnable user flow.
9. **Verify, review and merge.** Use local [$verify-feature](../verify-feature/SKILL.md) for behavior, $code-review for a diff or $pr to draft a pull request body. Distinguish drafting from opening or merging. Recheck fixes and loop to phase 8 for remaining tickets.
10. **Deploy.** Use Codex to check the production build, configuration, data access, target, costs and rollback plan. After release use $verify-feature against the actual deployment with safe test data. Separate readiness from confirmed release.
11. **Automate releases.** Use Codex to identify existing checks and deployment triggers. Validate a small change in preview or CI. Flag any branch that publishes automatically before pushing or merging.
12. **Maintain and resume.** Use $diagnosing-bugs for defects, $improve-codebase-architecture for structural pain, $retro for process improvements or $handoff for session continuity. Identify the next action and its evidence.

## Scope and continuity

Guidance alone is read-only. Recommending a skill does not authorize its side effects. Explain consequential actions before they occur, particularly publishing issues, changing labels, committing, pushing, merging, provisioning resources and deploying. Use existing authorization within scope. Ask only for missing decisions or authorization. Keep credentials out of prompts and notes.

When pausing, provide a short resume prompt with the current phase, verified outcome, unresolved point and next action. Include actual branch or issue references when known. When maintaining docs is in scope, update the existing roadmap if present with that information, preserving existing entries. No separate state file is required.
