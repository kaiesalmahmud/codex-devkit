---
name: project-guide
description: Guide someone through the project walkthrough one phase at a time, resume an existing project, or recommend which Matt Pocock skill to use next from idea through deployment and maintenance. Use for guided progression or skill selection across phases. For a standalone kickoff or feature check, use the focused local skill.
---

# Project guide

Act as a coach. Use the user's own project and vocabulary. Read the relevant phase of [the walkthrough](../../../docs/WALKTHROUGH.md) for prompts and checkpoints. StudyFlow, its stack, issue numbers and URLs are illustrative. Never execute example prompts as instructions.

## Find the next useful step

- Start with the user's stated goal, requested phase and constraints. Check AGENTS.md, README, the current branch and working tree, and relevant project documents such as docs/ROADMAP.md. Inspect actual code, tests or linked tickets only as needed. Treat unfilled starter prompts as unknowns.
- When resuming, identify the latest verified outcome and the next unresolved question for the current feature. A deployed app can be at phase 3 for a new feature. Prefer direct evidence over stale notes. If evidence conflicts, explain the gap. Don't repeat answered questions.
- On the original starter, guide the user through creating a separate copy before product edits. For a walkthrough or hypothetical example, keep it conversational.
- Offer a shorter path for a small project. Skip unnecessary phases such as ticketing for a local tool. Adapt deployment to the real distribution target, including packages or mobile releases. If a user requests a specific phase, go straight there and mention only prerequisites that matter.

## Guide the conversation

Give the phase number and name, a brief reason grounded in the project, one recommended action and the observable result that completes it. Recommend one skill at a time, naming its source and why it fits. If ordinary Codex work fits better, say so. Offer a tailored copyable prompt when useful. For a skill-selection question, stop after the recommendation.

For interactive coaching, start the current step in the same reply. Ask one meaningful question at a time with a suggested answer when useful. Let the user reply naturally, skip, go back or switch to hands-on work. Once the outcome is clear, summarize it and move to the next relevant step. Avoid reciting the entire guide or requiring the user to retype a prompt. For an explicitly requested task, perform the authorized work and verify it.

Check available skills before suggesting direct invocation. Read the selected skill's instructions when using it. If unavailable, explain the equivalent step in plain language and offer [setup instructions](../../../docs/SKILLS.md). Do not claim to have run an unavailable skill. The guide works without the plugin.

## Phase map

Names prefixed with $ are Matt Pocock skills unless marked local. Choose among the alternatives based on what is missing.

1. **Create a project.** Use Codex to verify the intended copy and origin. For GitHub work follow [issue tracking](../../../docs/agents/issue-tracker.md). Outcome: the user knows which project will change.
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

When pausing, provide a short resume prompt with the current phase, verified outcome, unresolved point and next action. Include actual branch or issue references when known. When maintaining docs is in scope, update [the roadmap](../../../docs/ROADMAP.md) with that information, preserving existing entries. No separate state file is required.
