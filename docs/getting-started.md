# Getting started with Codegress Agent Skills

## Install in a project

Use Node.js 22.20 or newer. The installer reads the public GitHub repository.

Run these commands from the project where you want to use the skill.

```sh
npx skills add codegress-com/agent-skills --list
npx skills add codegress-com/agent-skills --skill draft-release-notes --agent codex
npx skills list
```

For Codex, the installed skill is available in `.agents/skills/draft-release-notes/`. Open a new Codex session in the project. Mention `$draft-release-notes` to select the skill explicitly.

## Try the example

Give the agent a short set of changes you want covered. The following prompt uses sample release data.

> Use $draft-release-notes to draft notes for v1.4.0. Invoice exports now include the billing country in CSV. Fix a bug where users with read-only access could not download exports. Starting in v1.4.0, scheduled exports that use `LEGACY_EXPORT_DIR` must use `EXPORT_DIR` instead. Internal test helpers were renamed.

Expect a Markdown draft with the new CSV field as a highlight, the download fix, and an upgrade step for affected scheduled exports. The internal helper rename can be left out because the supplied changes describe no user impact.

## Update or remove the skill

```sh
npx skills update draft-release-notes
npx skills remove draft-release-notes
```

For a reproducible installation, append `@<tag-or-commit>` to the repository source in the install command. See the [Skills CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for all options.

For help or feedback, see [questions, issues, and suggestions](../CONTRIBUTING.md).
