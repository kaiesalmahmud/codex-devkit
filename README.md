# Codex DevKit

![Codex DevKit. Build new projects. Improve existing ones.](docs/assets/codex-devkit.png)

[![Validate DevKit](https://github.com/kaiesalmahmud/codex-devkit/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/kaiesalmahmud/codex-devkit/actions/workflows/validate.yml)
[![License MIT](https://img.shields.io/badge/license-MIT-45daad)](LICENSE)
[![Four local skills](https://img.shields.io/badge/local_skills-4-116b65)](#the-four-skills)
[![New and existing projects](https://img.shields.io/badge/workflows-new_%2B_existing-183450)](#choose-your-workflow)

Codex DevKit helps you turn an idea into a testable first release or find the next improvement in a working codebase. It includes four repository skills for OpenAI Codex, editable planning documents, and an installer that preserves existing files. You choose the stack.

**[Use this template](https://github.com/kaiesalmahmud/codex-devkit/generate)** · [Add to an existing repo](#existing-project) · [Walkthrough](docs/WALKTHROUGH.md) · [Cheat sheet](docs/WALKTHROUGH.md#skills-cheat-sheet) · [Changelog](CHANGELOG.md)

## Choose your workflow

```mermaid
flowchart LR
    A[New project] --> B[Define the first demo]
    B --> C[Build one user flow]
    D[Existing project] --> E[Audit current behavior]
    E --> F[Fix one verified gap]
    C --> G[Verify the result]
    F --> G
    G --> H[Review and release]
```

### New project

1. Select **[Use this template](https://github.com/kaiesalmahmud/codex-devkit/generate)**. Choose a repository name and visibility.
2. Clone your new repository with Git or GitHub Desktop. Open its root in Codex. All four skills come with the files.
3. Replace the idea below and paste the prompt into Codex. No package installation is required for planning.

```text
$project-guide I want to build a study group scheduler. Help me define
one useful demo. Ask one question at a time and keep the plan local.
```

A first demo could let a student vote for a meeting time, refresh the page and see their vote counted exactly once. Once you agree on that outcome, ask Codex to build it, run it locally and document the verified commands in your README.

### Existing project

Keep your current repository and history. With Git and Python 3.9+ installed, run these commands from the directory containing your existing project. Replace `my-existing-app` with its folder name.

```sh
git clone https://github.com/kaiesalmahmud/codex-devkit.git
cd codex-devkit
python scripts/install-skills.py "../my-existing-app"
```

Review the preview. If the destination is correct, copy the missing skill folders.

```sh
python scripts/install-skills.py "../my-existing-app" --apply
```

Open **your existing app** in Codex. The installer skips existing skills, including older versions. It leaves your code, README, project instructions, remotes and CI alone. See [manual installation and upgrades](docs/EXISTING_PROJECTS.md).

```text
$project-audit Trace the main user journey. Cite evidence for the
highest-impact problem and propose a regression test. Keep it read-only.
```

## The four skills

| Skill | Best time to use it | What to expect |
| --- | --- | --- |
| [`$project-guide`](.agents/skills/project-guide/SKILL.md) | Starting or resuming work | One decision at a time and a way to tell when the step is complete |
| [`$project-kickoff`](.agents/skills/project-kickoff/SKILL.md) | Scoping an idea | A first demo, acceptance criteria and deferred features |
| [`$project-audit`](.agents/skills/project-audit/SKILL.md) | Reviewing an existing project | Findings ranked by impact, effort and regression risk |
| [`$verify-feature`](.agents/skills/verify-feature/SKILL.md) | Checking a change | Passed, failed and unverified checks with evidence |

Type `$` in Codex to find a skill. If one is missing, reopen the project and check [skill setup](docs/SKILLS.md).

### More prompts to try

**Plan a release**

```text
$project-kickoff Plan a personal recipe organizer that works offline.
Recommend one first release and explain what can wait.
```

**Resume a project**

```text
$project-guide Read the roadmap and current branch. What have we
verified, and which decision should we make next?
```

**Verify a fix**

```text
$verify-feature Check that saving and reopening an experiment preserves
its units. Include older files and report any checks you cannot run.
```

## Optional integration and credits

[Matt Pocock](https://github.com/mattpocock) develops the separate [engineering skills collection](https://github.com/mattpocock/skills). The four local skills work independently. To add Matt’s plugin to your Codex profile, follow the [installation guide](docs/SKILLS.md#optional-extension-from-matt-pocock).

Use `$grill-with-docs` to resolve open decisions. In a project configured for GitHub Issues, `$to-spec` can publish a parent issue and `$to-tickets` can create linked tasks. Verify the destination before publishing.

## Documentation

- [StudyFlow walkthrough](docs/WALKTHROUGH.md) follows a student app through 12 steps from discovery to deployment.
- [Existing projects](docs/EXISTING_PROJECTS.md) covers adoption, audits, incremental fixes and regression testing.
- [Project instructions](AGENTS.md) and [GitHub Issues setup](docs/agents/issue-tracker.md) describe repository conventions.
- [Product](docs/PRODUCT.md), [design](docs/DESIGN.md), [architecture](docs/ARCHITECTURE.md), [roadmap](docs/ROADMAP.md) and [decision log](docs/DECISIONS.md) provide editable starting points.

## Validate DevKit

For contributors working on DevKit itself, run the same checks as [GitHub Actions](.github/workflows/validate.yml) from the repository root in a Python 3.12 environment.

```sh
python -m pip install PyYAML==6.0.3
python scripts/validate.py
python -B -m unittest discover -s tests -v
```

Validation checks the four skills’ metadata, tracked Markdown files’ local links and headings, and the installer’s behavior. It runs on pushes to DevKit’s main branch and pull requests. Template copies can run it manually. Add your own application tests when you start building.

## License

Created by [Kaies Al Mahmud](https://github.com/kaiesalmahmud). Independent community project distributed under the [MIT License](LICENSE). Keep the required notices when redistributing DevKit material.
