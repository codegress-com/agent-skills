---
name: draft-release-notes
description: Draft user-facing release notes from a supplied changelog, pull request summaries, or a Git range. Use when preparing release notes for a specific set of changes.
---

# Draft release notes

Use the supplied sources and release scope. If the user supplies a base and head ref, inspect their commit range and check the diff around any change with unclear impact. If the scope is missing, ask for the changes or refs to cover.

- Describe each change in terms of what users can now do or what works differently. Keep command names, configuration keys, and version requirements when readers need them to act.
- Combine changes that deliver the same outcome. Include internal work when the source shows a user-facing effect.
- Give breaking changes and upgrade steps their own section. Include the affected users, timing, and required action when the source establishes them. Flag any missing upgrade detail separately for the maintainer to verify.
- Keep unconfirmed details outside the release notes. Include a release name, version, or date only when the user or source supplies it.

Follow a user-supplied format when available. Otherwise, use the [release notes template](assets/release-notes.md) and omit empty sections. Return a Markdown draft.
