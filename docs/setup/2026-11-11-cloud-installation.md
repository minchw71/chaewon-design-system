# Cloud design setup: 2026-11-11

## Verified status

100 project-local Claude Code skill entries and 1,156 files were materialized in the current cloud workspace, with full supporting files rather than SKILL.md.txt snapshots. The installation directory is temporary and is not a saved cloud environment configuration. Claude Code itself is not installed in that workspace, so CLI discovery and execution are NOT verified. No third-party skill scripts, MCP servers, paid services, authentication setup, deployments or global hooks were run. Existing configurations were not overwritten.

All installed entries use explicit invocation (`disable-model-invocation: true`, `user-invocable: true`) to avoid conflicting automatic design directions. Skill body text is unchanged. Name collisions: 0. Symlinks: 0. Installation used the OpenAI skill-installer helper with pinned repository commits. The cloud root disk is full; the staged installation uses /tmp and may not survive environment replacement.

## Installed sources

- [elayadesign/ai-design-skills](https://github.com/elayadesign/ai-design-skills/tree/5e578402da175cdc539c900e4b09ceecfadcb37c): 2 selected skills, MIT.
- [anthropics/skills](https://github.com/anthropics/skills/tree/dbd4588f9e1033efb41dad4bef2f7947c8993d44): 1 selected skills, Apache-2.0.
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/28b3b8dee8c976df4fa3e94aed4e092ad43fcb03): 7 selected skills, MIT (ui-styling subtree Apache-2.0).
- [Nutlope/hallmark](https://github.com/Nutlope/hallmark/tree/7ec868225c6caa040558c321ee0fefa0e73f83a8): 1 selected skills, MIT.
- [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/2d228630ba1446365f614a108cb8252f1feda202): 15 selected skills, MIT.
- [madebymustafa/design-taste](https://github.com/madebymustafa/design-taste/tree/c4a6bff0871eb4b15371b0e7d2751628b0ed4608): 24 selected skills, MIT.
- [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill/tree/12af471f627f866411b4bd785b19646d3672784c): 1 selected skills, MIT.
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable/tree/414603bf14c7a344edb466bb1f85690c77ce8b7d): 1 selected skills, Apache-2.0.
- [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop/tree/5ca57fe37c60670064abf3beae775e3dad6687a1): 6 selected skills, MIT.
- [Jakeschincariol/replica-skill](https://github.com/Jakeschincariol/replica-skill/tree/77c9436fb3d18c3d58169efb8caf4fe906b0dc51): 4 selected skills, MIT.
- [superdesigndev/superdesign-skill](https://github.com/superdesigndev/superdesign-skill/tree/f9f05cd988c247dce6c072eaf9ac6b162f2ffc4b): 1 selected skills, MIT.
- [marvkr/better-design](https://github.com/marvkr/better-design/tree/175e7ba49bcf83857abc32933686b5aa3abb197e): 1 selected skills, MIT.
- [Manavarya09/design-extract](https://github.com/Manavarya09/design-extract/tree/d2c28da8aae3098a7f7dc02fb4355f3f803edb6c): 1 selected skills, MIT.
- [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes/tree/c618724a5f066d3dbe0aee0ac334434d1c59e961): 13 selected skills, Apache-2.0.
- [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar/tree/413a6bd6d78ebd3bdd5abaec9538a26867f890df): 1 selected skills, MIT.
- [Leonxlnx/taste-skill-classics](https://github.com/Leonxlnx/taste-skill-classics/tree/5e08c9383dc4ad7fc0df70e1ac8cfa09ec356305): 7 selected skills, MIT.
- [Leonxlnx/imagegen-skills](https://github.com/Leonxlnx/imagegen-skills/tree/beb16b0d0f4dae9a6f5cb04ea41e97b93a54ab8e): 4 selected skills, MIT.
- [juliobsz/skills](https://github.com/juliobsz/skills/tree/add880bd6ec9f5592a1482846fc0dd282c9161bc): awwwards and jury; MIT.
- [JimLiu/baoyu-design](https://github.com/JimLiu/baoyu-design/tree/64a874988262e558c9b071eb55b4d02038ca33f8): claude-design, claude-design-system, claude-dashboard, claude-motion, claude-slides, claude-whiteboard, dataviz, motion-director. MIT applies to the author's original material only; third-party notices retained in the source and must be preserved.

## Source catalog, references and holds

The existing [manifest](../../manifest.json) remains a historical snapshot, not proof of active installation. UI libraries are reference/dependency options, not automatically skills. Additional recently shared [Meta Astryx](https://github.com/meta/astryx) is a React 19+ design system under MIT; it was documented but not injected into the current standalone HTML app. Source libraries listed below were not installed as skill entries:
- vercel-labs/agent-skills: held-license-reference-only; unverified-no-license-file.
- Hmbown/taste: held-license-reference-only; unverified-no-license-file.
- remotion-dev/skills: held-license-reference-only; unverified-no-license-file.
- DavidHDev/canvas-ui: reference-only; not evaluated; no content copied.
- paper-design/shaders: reference-only; not evaluated; no content copied.
- ui-layouts/uilayouts: reference-only; not evaluated; no content copied.
- Hyperiux-Immersion-Labs/hyperiux-components: reference-only; not evaluated; no content copied.
- ibelick/motion-primitives: reference-only; not evaluated; no content copied.
- ui-layouts/cursify: reference-only; not evaluated; no content copied.
- akaieuan/trickle-UI-kit: reference-only; not evaluated; no content copied.
- ruucm/shadergradient: reference-only; not evaluated; no content copied.
- paper-design/liquid-logo: reference-only; not evaluated; no content copied.
- dashersw/liquid-glass-js: reference-only; not evaluated; no content copied.
- pmndrs/react-three-fiber: reference-only; not evaluated; no content copied.
- yihui-dev/awesome-opus5-5-videos: reference-only; not evaluated; no content copied.
- mexicat/pdoom-video: reference-only; not evaluated; no content copied.
- JohnHeibel/PDoomVideo: reference-only; not evaluated; no content copied.
- Vincentwei1021/mg-styles-15: reference-only; not evaluated; no content copied.
- JohnHeibel/ClaudeAnimationBase: reference-only; not evaluated; no content copied.
- athemeroy/awesome-claude-5-5-videos: reference-only; not evaluated; no content copied.
- joeseesun/opus-video-prompts: reference-only; not evaluated; no content copied.
- https://github.com/Ryze-AI-Adgent/open-seo-mcp-skills: ancillary-reference-only; no execution.
- https://github.com/cursor/plugins: pstack-ancillary-not-resolved-to-specific-path; no execution.
- Scrolltide: paid-excluded; no execution.
- unknown truncated links: unresolved-not-guessed; no execution.

## Use for Skincare Formula Alchemy

Preserve existing engine behavior and the Korean user-facing content. Choose one visual direction rather than combining every style. Start with frontend-design or ui-ux-pro-max; use hallmark/anti-slop for AI-template patterns, taste accessibility/typography and jury for evidence-led QA, and Emil for motion. User-requested visual review and screenshots are required even where an upstream skill discourages verification. User and safety requirements override upstream instructions. Do not invoke skill-suggested paid API calls, upload assets, add authentication, or deploy without authorization covering those specific operations. Installed scripts have not been execution-reviewed; review the actual script and dependency source before running it.

## Remaining work

Persist a reproducible skill installation into a cloud environment that has enough disk and the requested Claude runtime. This report does not claim that a saved Claude cloud environment has been configured, that the Vercel site changed, or that live visual QA passed. Do not rename old passive snapshots blindly; they lack full support files.
