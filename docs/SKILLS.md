# Using skills in Codex

A skill is a reusable set of instructions for a particular task. The root [AGENTS.md](../AGENTS.md) covers everyday work. These two skills travel with the repository under [OpenAI's repository skill convention](https://developers.openai.com/codex/skills/).

| Local skill | Example request |
| --- | --- |
| [Project Kickoff](../.agents/skills/project-kickoff/SKILL.md) | `$project-kickoff Plan a private recipe organizer for my family. Keep hosting costs low.` |
| [Verify Feature](../.agents/skills/verify-feature/SKILL.md) | `$verify-feature Check that saved recipes survive a reload and invalid entries can be corrected.` |

Type `$` in Codex to find a skill. If a new skill is missing, reopen the project or restart Codex. You can also ask Codex to read the linked SKILL.md and follow it.

## Optional extension from Matt Pocock

[Matt Pocock's collection](https://github.com/mattpocock/skills) offers more specialized engineering workflows. It is separate from the two skills above. Review the instructions before installing, especially workflows that interact with issue trackers or pull requests.

For the auto-updating plugin, run these commands in a terminal with the Codex CLI installed.

```sh
codex plugin marketplace add mattpocock/skills
codex plugin add mattpocock-skills@mattpocock
```

In each new project, select `setup-matt-pocock-skills` from the Codex skill picker. Choose where tickets live, which labels to use and where documentation belongs. For a solo project, start with local files and the existing `docs/` folder. Review the resulting instructions for overlap with AGENTS.md.

| When | Skill to select | Example request |
| --- | --- | --- |
| A requirement is unclear | grill-with-docs | Challenge my assumptions about who can edit a shared recipe. |
| The behavior is agreed | to-spec | Turn the agreed permissions into a written specification. |
| A feature is ready to build | tdd | Add one passing behavior at a time, starting with a failing test. |
| Something broke | diagnosing-bugs | Reproduce why a saved recipe disappears after refresh. |

For editable copies instead, use `npx skills@latest add mattpocock/skills -a codex` with Node.js installed. Choose the needed skills and include `setup-matt-pocock-skills`. Review the changes, keep the lockfile and update deliberately with `npx skills@latest update`. Pick one installation method to avoid duplicates. See the [upstream installation guide](https://github.com/mattpocock/skills#installation-30-second-setup) for changes.
