# Improve an existing project

Keep your existing Git history, release process and project instructions. You can add the four skills without adopting this template’s documentation structure or GitHub settings.

## Add the skills

From a local checkout of **Codex Project Starter**, run the preview with Python 3.9 or newer. Replace the example path with the root of your existing Git checkout. Quoting the path also works for folders with spaces.

```sh
python scripts/install-skills.py "../my-existing-app"
```

Check the target and the list of folders. To copy the missing skills, run the same command with `--apply`.

```sh
python scripts/install-skills.py "../my-existing-app" --apply
```

The installer only adds missing folders under `.agents/skills/`. It skips **every** existing skill directory, including older versions. Review those differences manually before updating them. It leaves the destination’s README, AGENTS.md, license, application code, tests, workflows, remotes and issue tracker alone. It never commits or pushes.

Alternatively, copy the four directories under [the starter’s skills folder](../.agents/skills) by hand, preserving any existing folders. Keep the [MIT notice](../LICENSE) with redistributed copies of the starter material, for example in your third-party notices.

Open the **existing project** in Codex. Type `$` to check the skill picker. Restart Codex if needed. The optional Matt Pocock plugin is installed separately per user profile. The guide and audit work without it.

## Choose a first action

**Explore an unfamiliar repository.** Start with an assessment in chat.

```text
$project-audit Trace the most important user journey. Identify what works,
what could break and the highest-impact improvement. Cite files and
checks, separate observations from assumptions, and leave the repo untouched.
```

**Plan an improvement.** Use the guide to turn a finding into a small change.

```text
$project-guide Use the audit above. Help me choose one change with a
measurable benefit. Keep the plan in chat and ask one question at a time.
```

**Work on a known problem.** Skip the general review when you already know what needs fixing.

```text
$project-guide A saved experiment loses its units after reload. Reproduce
that behavior with a small fixture, add a regression test and fix it.
Keep existing saved experiments compatible. Do not commit or deploy.
```

**Check the result.** Use the original baseline for comparison.

```text
$verify-feature Confirm that both old and new experiments reopen with
the right units. Run the relevant checks and list anything unverified.
```

## Example for scientific software

Suppose a virtual instrument displays a frequency in MHz but exports values in Hz. Check a 3.4 MHz input against an expected export of 3,400,000 Hz, then reopen it and verify the original display. Different units are acceptable when explicitly labeled and converted correctly. A report should identify the conversion and round-trip evidence before claiming a bug.

For a deployed app, also identify generated files, compatibility guarantees and the release trigger. Keep audit results in chat unless the owner asks to save them. When adopting repository instructions, merge the relevant guidance into existing conventions and keep established test and build commands.

## Updating an older starter copy

Run the preview first. If Project Guide is already present, compare its `SKILL.md` and `agents/openai.yaml` with this version and merge the existing-project changes. Copy Project Audit alongside it. A skipped guide continues using its original instructions until updated.
