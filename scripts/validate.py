"""Validate the four DevKit skills and this repository's local Markdown links."""
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ("project-guide", "project-kickoff", "project-audit", "verify-feature")


def check_skill(folder):
    name = folder.name
    raw = (folder / "SKILL.md").read_text(encoding="utf-8")
    header = re.match(r"\A---\n(.*?)\n---\n(.+)", raw, re.S)
    if not header or not header[2].strip():
        raise ValueError("Expected YAML front matter and a skill body")
    meta = yaml.safe_load(header[1])
    if not isinstance(meta, dict) or meta.get("name") != name:
        raise ValueError("Name must match the skill directory")
    if not isinstance(meta.get("description"), str) or not meta["description"].strip():
        raise ValueError("Missing description")
    ui = yaml.safe_load((folder / "agents/openai.yaml").read_text(encoding="utf-8"))["interface"]
    for key in ("display_name", "short_description", "default_prompt"):
        if not isinstance(ui[key], str) or not ui[key].strip():
            raise ValueError(f"Invalid {key}")
    if not re.search(r"\$" + re.escape(name) + r"(?![\w-])", ui["default_prompt"]):
        raise ValueError("Default prompt must invoke this skill")


def prose(path):
    text = path.read_text(encoding="utf-8")
    return re.sub(r"^```.*?^```[ \t]*$", "", text, flags=re.M | re.S)


def anchors(path):
    for title in re.findall(r"^#{1,6}\s+(.+)$", prose(path), re.M):
        yield re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


def check_links(path, root):
    count = 0
    for href in re.findall(r"\]\(([^)\s]+)\)", prose(path)):
        url = urlsplit(href)
        if url.scheme or url.netloc:
            continue
        target = (path.parent / unquote(url.path)).resolve() if url.path else path
        if not target.is_relative_to(root) or not target.exists():
            raise ValueError(f"Missing or out-of-tree link {href}")
        if url.fragment and unquote(url.fragment) not in anchors(target):
            raise ValueError(f"Missing heading {href}")
        count += 1
    return count


def main():
    issues = []
    for name in SKILLS:
        try:
            check_skill(ROOT / ".agents/skills" / name)
        except (OSError, ValueError, TypeError, KeyError, yaml.YAMLError) as error:
            issues.append(f"{name}: {error}")
    files = subprocess.check_output(["git", "ls-files", "-z", "*.md"], cwd=ROOT)
    count = 0
    for relative in files.decode("utf-8").split("\0"):
        if relative:
            try:
                count += check_links(ROOT / relative, ROOT)
            except (OSError, ValueError) as error:
                issues.append(f"{relative}: {error}")
    if issues:
        sys.exit("\n".join(issues))
    print(f"Validated {len(SKILLS)} skills and {count} local links.")


if __name__ == "__main__":
    main()
