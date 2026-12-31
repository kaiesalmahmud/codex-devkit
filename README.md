# Project starter

Start a website, app, service or command-line tool with Codex. This template includes planning documents and three project skills. There is no runtime, package manager or app code to install yet.

## Start a project

Choose **Use this template → Create a new repository** on GitHub. Pick a name and visibility, then clone the new repository and open its root in Codex. For interactive guidance, try this prompt.

> $project-guide I want to build a study group scheduler. Guide me one step at a time and recommend the right skill as we go.

To pick up later, try `$project-guide Resume from my roadmap and current branch.` You can also [read the full walkthrough](docs/WALKTHROUGH.md) or jump to the [skills cheat sheet](docs/WALKTHROUGH.md#skills-cheat-sheet).

### Quick start with just the kickoff skill

1. Paste the prompt below and replace the example with your idea.
2. Review the first demo and its acceptance criteria. When ready, ask Codex to build it and document the exact setup and test commands.
3. Run `$verify-feature` with the name of the feature. Review any unverified behavior before sharing the result.

> $project-kickoff I want a website where a study group can pick a meeting time. Ask me one question at a time, recommend a simple approach, and fill in the project docs. Plan only for now.

To build the first demo, try this follow-up.

> Build the first roadmap item. Run it locally, test the acceptance criteria, and update the README so I can run it myself.

## Optional GitHub workflow

With Matt Pocock's plugin installed in Codex, use `$to-spec` to publish an agreed plan to the new project's GitHub Issues and `$to-tickets` to split it into linked tasks. The [skills guide](docs/SKILLS.md) covers setup and examples. All three local skills work independently.

## Project guide

| File | What belongs here |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Working agreements for Codex |
| [Product](docs/PRODUCT.md) | Who needs it, why, and first release scope |
| [Design](docs/DESIGN.md) | User flow, interaction and recovery |
| [Architecture](docs/ARCHITECTURE.md) | Stack, data, configuration and operations |
| [Roadmap](docs/ROADMAP.md) | Next demo and acceptance checks |
| [Decisions](docs/DECISIONS.md) | Important choices and tradeoffs |
| [Skills](docs/SKILLS.md) | Local workflows and Matt Pocock's optional plugin |

## Reuse and maintenance

Changes to this starter do not automatically reach projects created from it. Keep general improvements here and product-specific decisions in each copy. Review the [MIT license](LICENSE) before distributing a new project and retain required notices.
