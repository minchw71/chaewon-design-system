# Claude Design source import

Connection status: NOT REGISTERED. Existing personal target reported by parent: https://claude.ai/artifact/NrKV997tw2uSaFeYaLJS1X . Reuse that existing empty template; do not create a duplicate. Buttons displayed inside that artifact were example content, not a native synchronization feature; a parent-observed click returned “No Claude session found” and no sync occurred. Parent will deliver source files through a real Claude conversation. Its current visual identity has not been approved. This deliverable is a local source pack. No Claude account, workspace settings, plan change or publication has been used.

Official guide, checked 2026-10-27: https://support.claude.com/en/articles/14604397-set-up-your-design-system-in-claude-design

The guide supports source/file imports, including component code and visual reference documents. For existing React design systems, it describes `/design-sync` in Claude Code. No mandatory token JSON schema was verified. Our CSS custom properties and optional JSON decisions are portable source conventions, not an asserted Claude import schema.

1. Review design-system/GUIDE.md and DECISIONS.json. Decide the brand, typography, palette, density and component conventions; replace proposals with approved values.
2. Later, in your already authorized Claude Design context, import the design-system folder (or the separate source-pack archive if accepted). It contains the guide, CSS, React source and HTML specimen. Do not import the upstream skills collection as if it were a component library. Archive acceptance is not tested; extract and upload individual supported source files if needed.
3. Tell Claude: “Use this as a configurable neutral base. All unapproved fields remain proposals. Extract semantic tokens, component states and layout patterns. Do not invent our brand identity.”
4. Inspect a landing-page and a settings-form test project, compare with the specimen, test keyboard use and responsive behavior, and resolve proposed decisions.
5. Publishing or setting an organization default requires a later explicit user action. Leave it unpublished during review.

For `/design-sync`, first integrate and verify the components in a real React codebase. These minimal TSX examples alone are not evidence of an integrated application. Actual import, sync and registration remain pending outside this zero-budget offline preparation.
