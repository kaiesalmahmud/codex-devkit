# Codex Project Starter

Turn an idea into a first working demo with Codex. This GitHub template gives you a guided interview, a place to record decisions, and a way to check that each feature works. Choose the language, framework, and hosting provider when you know what the project needs.

**[Use this template](https://github.com/kaiesalmahmud/codex-project-starter/generate)** · [StudyFlow walkthrough](docs/WALKTHROUGH.md) · [Skills cheat sheet](docs/WALKTHROUGH.md#skills-cheat-sheet)

## Quick start

1. Select **Use this template → Create a new repository**. Choose a name and visibility.
2. Clone **your new repository** with GitHub Desktop or Git, then open its root folder in Codex.
3. Paste the prompt below, replacing the example with your idea. The three local skills come with the repository. No package installation is needed to start planning.

```text
$project-guide I want to build a study group scheduler. Help me decide
what to build first. Ask one question at a time and keep the plan local.
```

A useful first demo could let a student vote for one meeting time, reload the page, and see that their vote counted exactly once. Once you've agreed on a demo, try this follow-up.

```text
Build the first demo from our roadmap. Run it locally, verify the
acceptance criteria, and document the setup and test commands in README.md.
```

## Choose a starting point

| If you want to… | Use | What you get |
| --- | --- | --- |
| Start or resume a project | [`$project-guide`](.agents/skills/project-guide/SKILL.md) | The next decision, a recommendation, and a checkpoint |
| Scope a first release | [`$project-kickoff`](.agents/skills/project-kickoff/SKILL.md) | A product brief, a first demo, and a list of what can wait |
| Check a finished feature | [`$verify-feature`](.agents/skills/verify-feature/SKILL.md) | Evidence for each requirement, failures, and anything still unverified |

To resume in a fresh chat, try `$project-guide Read the roadmap and current branch. What have we verified, and what comes next?`

## Optional workflow with Matt Pocock’s skills

[Matt Pocock’s plugin](https://github.com/mattpocock/skills) adds interviews, specifications, ticket planning, test-driven development, and code review. Install it once per Codex profile using the [skills setup guide](docs/SKILLS.md). Project Guide can also walk you through the work without the plugin.

For a larger app, use `$grill-with-docs` to resolve open questions. When you're ready to share the plan, `$to-spec` publishes a parent issue and `$to-tickets` creates linked tasks. Verify that `origin` points to your new repository before publishing. See [GitHub Issues setup](docs/agents/issue-tracker.md) for permissions and [triage labels](docs/agents/triage-labels.md).

## Where project decisions live

| File | What to record |
| --- | --- |
| [AGENTS.md](AGENTS.md) | How Codex should work in this project |
| [Product](docs/PRODUCT.md) | Who the product serves and what the first release includes |
| [Design](docs/DESIGN.md) | User journeys, interface states, and error recovery |
| [Architecture](docs/ARCHITECTURE.md) | Technology choices, data access, and deployment |
| [Roadmap](docs/ROADMAP.md) | The next demo, acceptance checks, and completed work |
| [Decisions](docs/DECISIONS.md) | Why important choices were made and when to revisit them |

The [12-step walkthrough](docs/WALKTHROUGH.md) follows StudyFlow, a student assignment tracker, from the first interview through deployment. Its prompts and stack are examples you can adapt.

## Reuse and license

Each new repository is independent. Later changes to this starter won't automatically reach existing projects. Once you have working code, tailor this README to your project and keep the run and test commands current.

Released under the [MIT License](LICENSE). Retain the required notices when reusing the template.
