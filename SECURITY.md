# Security

Report vulnerabilities privately through [GitHub Security Advisories](https://github.com/codegress-com/agent-skills/security/advisories/new) when private reporting is available, or contact a Codegress maintainer directly. Include the affected skill and commit or tag, the agent and environment, the impact, and a minimal reproduction with synthetic data. Keep credentials, private prompts, and customer data out of reports.

Skills can direct an agent to use tools or execute bundled scripts. Review changes to skill instructions, scripts, external dependencies, and data destinations before merging. Document required services and permissions in the skill, and use only services approved to receive the relevant data.

CI checks the skill format and installer behavior with a read-only GitHub token. The installation check copies files into a temporary project and leaves execution of bundled scripts to a separate behavioral review.
