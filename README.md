# Codegress Agent Skills

Reusable agent workflows from Codegress, packaged in the [Agent Skills](https://agentskills.io/specification) format.

## Catalog

The catalog is empty. Published skills will be listed here with their purpose, verified agents, and prerequisites.

## Install

Use Node.js 22.20 or newer. This repository is private, so authenticate Git for GitHub or run `gh auth login` with an account that can access it.

List available skills.

```sh
npx skills add codegress-com/agent-skills --list
```

From the project where you want to use a skill, replace `skill-name` with its name from the catalog. This example installs it for Codex.

```sh
npx skills add codegress-com/agent-skills --skill skill-name --agent codex
```

Use `--agent claude-code` or `--agent cursor` to target those agents, or omit `--agent` to use the installer's selection. Add `--global` to install for your user across projects. To reproduce an installation, use `codegress-com/agent-skills@<tag-or-commit>` as the source.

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
