# Claude Code discovery

Open this repository as the project root in an existing Claude Code installation. Claude Code discovers `.claude/skills/<name>/SKILL.md`; the seven included wrappers use unique names and `disable-model-invocation: true` so they are invoked explicitly. Type `/ds-intake` to start, then select a command from the routing guide. No installer, plugin marketplace or global copy is needed. Starting Claude Code may use the user's existing plan; this build did not launch it.

Do not rename upstream SKILL.md.txt snapshots into active SKILL.md files. Their scripts, dependencies and supporting references are absent. Revisit the hold and inspect complete supporting files before any future activation. Do not copy wrappers into unrelated projects without choosing their scope.

Discovery behavior reference, checked 2026-10-27: https://code.claude.com/docs/en/skills
