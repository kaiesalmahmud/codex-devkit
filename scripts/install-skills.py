"""Copy the four local skills into an existing Git checkout, preserving existing files."""
import argparse
import os
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("project-audit", "project-guide", "project-kickoff", "verify-feature")


def install(target, apply=False):
    target = Path(target).resolve(strict=True)
    if target == ROOT or ROOT in target.parents or not (target / ".git").exists():
        raise ValueError("Choose the root of a separate Git checkout.")
    dest = target / ".agents" / "skills"
    for folder in (dest.parent, dest):
        if os.path.lexists(folder):
            if folder.is_symlink() or folder.resolve() != folder:
                raise ValueError(f"Refusing redirected directory {folder}")
            if not folder.is_dir():
                raise ValueError(f"Expected a directory at {folder}")
    pending = []
    print(f"Target: {target}")
    for name in NAMES:
        src = ROOT / ".agents" / "skills" / name
        dst = dest / name
        if os.path.lexists(dst):
            print(f"Keep existing {dst}")
            continue
        if not (src / "SKILL.md").is_file() or not (src / "agents" / "openai.yaml").is_file():
            raise ValueError(f"Incomplete source skill {name}")
        pending.append((src, dst))
    for src, dst in pending:
        if apply:
            shutil.copytree(src, dst)
            print(f"Added {dst}")
        else:
            print(f"Would add {dst}")
    if not apply:
        print("Preview only. Pass --apply to copy missing skills.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", help="Root folder of the existing project")
    parser.add_argument("--apply", action="store_true", help="Copy missing skill directories")
    args = parser.parse_args()
    try:
        install(args.target, args.apply)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
