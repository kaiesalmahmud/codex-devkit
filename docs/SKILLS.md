# Using skills in Codex

See the [StudyFlow walkthrough](WALKTHROUGH.md) for copyable prompts from idea to deployment, or jump to the [skills cheat sheet](WALKTHROUGH.md#skills-cheat-sheet).

A skill is a reusable set of instructions for a particular task. The root [AGENTS.md](../AGENTS.md) covers everyday work. These four skills follow [OpenAI's repository skill convention](https://developers.openai.com/codex/skills/). You can [add them to an existing project](EXISTING_PROJECTS.md) without replacing its instructions.

| Local skill | Example request |
| --- | --- |
| [Project Guide](../.agents/skills/project-guide/SKILL.md) | `$project-guide We have a working prototype. What phase comes next and which Matt Pocock skill would help?` |
| [Project Audit](../.agents/skills/project-audit/SKILL.md) | `$project-audit Review the data export flow. Identify reproducible problems and rank the fixes. Read only.` |
| [Project Kickoff](../.agents/skills/project-kickoff/SKILL.md) | `$project-kickoff Plan a private recipe organizer for my family. Keep hosting costs low.` |
| [Verify Feature](../.agents/skills/verify-feature/SKILL.md) | `$verify-feature Check that saved recipes survive a reload and invalid entries can be corrected.` |

Type `$` in Codex to find a skill. If a new skill is missing, reopen the project or restart Codex. You can also ask Codex to read the linked SKILL.md and follow it.

## Optional extension from Matt Pocock

[Matt Pocock's collection](https://github.com/mattpocock/skills) offers more specialized engineering workflows. Project Guide recommends relevant skills as you go. If a skill is unavailable, the guide can walk you through the work directly.

The template already includes the [GitHub Issues configuration](agents/issue-tracker.md), [triage labels](agents/triage-labels.md) and [domain conventions](agents/domain.md). New projects inherit those files. The plugin is installed once per Codex user profile.

On a machine without the plugin, run these commands in a terminal with the Codex CLI installed.

```sh
codex plugin marketplace add mattpocock/skills
codex plugin add mattpocock-skills@mattpocock
```

Open a fresh Codex session in the new clone. Use the GitHub connector or authenticate the GitHub CLI with `gh auth login`. To check the setup, ask Codex to verify the current project and initialize any missing triage labels without opening issues. Label creation requires write access. Rerun `$setup-matt-pocock-skills` only to change the setup.

Try `$grill-with-docs` to refine the plan. When ready to publish on GitHub, use `$to-spec` and then `$to-tickets`. For private brainstorming, use `$project-kickoff` and keep the plan in the working tree.

| When | Skill to select | Example request |
| --- | --- | --- |
| A requirement is unclear | grill-with-docs | Challenge my assumptions about who can edit a shared recipe. |
| The behavior is agreed | to-spec | Turn the agreed permissions into a written specification. |
| A feature is ready to build | tdd | Add one passing behavior at a time, starting with a failing test. |
| Something broke | diagnosing-bugs | Reproduce why a saved recipe disappears after refresh. |

For editable copies instead, use `npx skills@latest add mattpocock/skills -a codex` with Node.js installed. Choose the needed skills and include `setup-matt-pocock-skills`. Review the changes, keep the lockfile and update deliberately with `npx skills@latest update`. Pick one installation method to avoid duplicates. See the [upstream installation guide](https://github.com/mattpocock/skills#installation-30-second-setup) for changes.
