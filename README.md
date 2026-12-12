# Codegress Agent Skills

Reusable agent workflows from Codegress, packaged in the [Agent Skills](https://agentskills.io/specification) format.

## Catalog

| Skill | What it does | Verified agent | Prerequisites |
| --- | --- | --- | --- |
| [draft-release-notes](skills/draft-release-notes/SKILL.md) | Drafts release notes from a list of changes, PR summaries, or a Git range. | Codex (installation) | Change summaries or a local Git repository with the relevant refs |

## Install

Use Node.js 22.20 or newer. You can install skills directly from the public GitHub repository.

List available skills.

```sh
npx skills add codegress-com/agent-skills --list
```

From the project where you want to use a skill, install it by its catalog name. This example installs the release notes skill for Codex.

```sh
npx skills add codegress-com/agent-skills --skill draft-release-notes --agent codex
```

Use `--agent claude-code` or `--agent cursor` to target those agents, or omit `--agent` to use the installer's selection. Add `--global` to install for your user across projects. To reproduce an installation, use `codegress-com/agent-skills@<tag-or-commit>` as the source.

See the [getting started guide](docs/getting-started.md) for an example prompt, expected output, and commands to update or remove the skill.

See the [Skills CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add) for source formats and options.

## Repository layout

```text
skills/
└── skill-name/
    ├── SKILL.md
    ├── assets/       # optional templates or other resources
    ├── references/   # optional background material
    └── scripts/      # optional executable helpers
```

[Questions, issues, and suggestions](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)
