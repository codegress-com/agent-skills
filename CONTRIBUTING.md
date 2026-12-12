# Report issues and share feedback

Use GitHub Issues to ask a question, report a problem, or propose a skill. Codegress maintainers review the issues and handle repository changes and pull requests. [Search existing issues](https://github.com/codegress-com/agent-skills/issues) before opening a new one.

| What you need | What to include |
| --- | --- |
| [Ask a question](https://github.com/codegress-com/agent-skills/issues/new?template=question.yml) | What you are trying to do, the agent you are using, and where you got stuck |
| [Report a problem](https://github.com/codegress-com/agent-skills/issues/new?template=bug.yml) | The skill, installed ref, agent, expected result, and a minimal example |
| [Suggest an improvement](https://github.com/codegress-com/agent-skills/issues/new?template=feature.yml) | The task, where the current workflow falls short, and the expected outcome |

Write in English and use synthetic examples. Report vulnerabilities through the [security reporting process](SECURITY.md).

## Maintainer workflow

1. Start from the latest `main` on a topic branch and open a pull request.
2. Keep each skill in `skills/<name>/`. Match its folder to the YAML `name` in `SKILL.md`. Describe when the agent should use it and keep referenced files inside the skill directory.
3. Add a link to the skill's `SKILL.md` in the README catalog. Include its purpose, verified agents, and any prerequisites.
4. Run the same check as CI, then include a synthetic input and the expected result when skill behavior changes.
5. Resolve review conversations and wait for **Required CI** before squash-merging.

The intended GitHub policy requires a pull request, resolved review conversations, and passing CI for changes to `main`. It also blocks force pushes and deletion of that branch. Repository administrators enable enforcement when the GitHub plan supports it.

### Local verification

Use Python 3.11 or newer and Node.js 22.20 or newer.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-ci.txt
python scripts/check-skills.py
```

The check validates the layout, README catalog, and Agent Skills frontmatter. It copies the skills into a temporary Codex project through the same CLI users install with.
