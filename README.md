# Project starter

Start a website, app, service or command-line tool with Codex. This template includes planning documents and two project skills. There is no runtime, package manager or app code to install yet.

## Start a project

**[Follow the step-by-step walkthrough](docs/WALKTHROUGH.md)** for a sample app from idea to deployment, or jump to the [skills cheat sheet](docs/WALKTHROUGH.md#skills-cheat-sheet).

1. Choose **Use this template → Create a new repository** on GitHub. Pick a name and visibility, then clone the new repository and open its root in Codex.
2. Paste the prompt below and replace the example with your idea.
3. Review the first demo and its acceptance criteria. When ready, ask Codex to build it and document the exact setup and test commands.
4. Run `$verify-feature` with the name of the feature. Review any unverified behavior before sharing the result.

> $project-kickoff I want a website where a study group can pick a meeting time. Ask me one question at a time, recommend a simple approach, and fill in the project docs. Plan only for now.

To build the first demo, try this follow-up.

> Build the first roadmap item. Run it locally, test the acceptance criteria, and update the README so I can run it myself.

## Optional GitHub workflow

With Matt Pocock's plugin installed in Codex, use `$to-spec` to publish an agreed plan to the new project's GitHub Issues and `$to-tickets` to split it into linked tasks. The [skills guide](docs/SKILLS.md) covers setup and examples. Both local skills also work independently.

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
