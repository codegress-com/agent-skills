"""Validate the catalog and smoke-test installation in a temporary project."""

import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
SKILLS_CLI = "skills@1.10.1"


def check_catalog(skill_names):
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    _, heading, tail = readme.partition("\n## Catalog\n")
    if not heading:
        raise SystemExit("README.md is missing the Catalog section.")
    catalog = tail.split("\n## ", maxsplit=1)[0]
    links = re.findall(r"\]\(skills/([a-z0-9-]+)/SKILL\.md\)", catalog)
    if sorted(links) != skill_names:
        raise SystemExit(
            f"README catalog must link to every skill exactly once. "
            f"Expected {skill_names}, found {sorted(links)}."
        )


def check_installation(skill_names):
    with tempfile.TemporaryDirectory(prefix="agent-skills-") as directory:
        subprocess.run(
            [
                "npx", "--yes", "--ignore-scripts", SKILLS_CLI, "add", str(ROOT),
                "--no-config", "--skill", "*", "--agent", "codex",
                "--copy", "--yes", "--no-gitignore",
            ],
            cwd=directory,
            env={**os.environ, "DO_NOT_TRACK": "1"},
            check=True,
        )
        installed = sorted(
            skill_file.parent.name
            for skill_file in (Path(directory) / ".agents" / "skills").glob("*/SKILL.md")
        )
        if installed != skill_names:
            raise SystemExit(f"Installer found {installed}. Expected {skill_names}.")


def main():
    skills = []
    for path in sorted((ROOT / "skills").iterdir()):
        if path.name == ".gitkeep":
            continue
        if not path.is_dir() or path.is_symlink() or not (path / "SKILL.md").is_file():
            raise SystemExit(f"Expected a skill directory with SKILL.md at {path.relative_to(ROOT)}.")
        if any(item.is_symlink() for item in path.rglob("*")):
            raise SystemExit(f"Bundle skill resources as files in {path.relative_to(ROOT)}.")
        result = subprocess.run(["skills-ref", "validate", str(path)])
        if result.returncode:
            return result.returncode
        skills.append(path.name)

    check_catalog(skills)
    if skills:
        check_installation(skills)
    print(f"Verified the catalog and {len(skills)} skills.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
