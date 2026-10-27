# Configurable neutral base — PROPOSED

Approval status: no brand decisions supplied. This is a small source specimen, not an established brand system. System fonts, grayscale values, spacing and shapes below are proposed working defaults. DECISIONS.json is an ordinary decision record, not a Claude-specific schema.

## Foundations

Use semantic roles rather than hard-coded brand values: canvas, surface, text, muted text, border, action, action text, focus. The CSS supplies grayscale proposals with high text contrast. Typography uses the local operating-system sans-serif stack; no font download or license dependency. Type scale: 0.875, 1, 1.25, 2 rem. Spacing: 0.25, 0.5, 0.75, 1, 1.5, 2, 3 rem. Proposed max readable width 68rem, body leading 1.5, corner radius 0.5rem; no decorative shadow.

## Components and states

| Component | Anatomy | States | Behavior |
| --- | --- | --- | --- |
| Button | native button + text | default, hover, focus-visible, disabled, busy | keyboard activation; busy keeps label and announces status |
| Field | label + input + hint + error | default, focus, disabled, error | stable id, aria-describedby; aria-invalid when invalid |
| Panel | heading + content | normal, empty, loading, error | semantic section; status text rather than spinner-only |
| Notice | heading + explanation | information, error | error uses text and border, not color alone |

Use one primary action per panel. Show exact error and recovery instruction. Disabled actions include a nearby reason. Keep labels visible; placeholders are examples only. A status region announces completed local actions without moving focus. Do not invent data or claim submissions were sent.

## Layout and accessibility

Start with a single column; allow a two-column specimen grid above 48rem. Keep content usable at 320px and 200% zoom. Buttons have minimum 44px touch height. Focus is a visible two-pixel outline with offset; native controls keep keyboard behavior. Check text at 4.5:1 and large text / component boundaries as appropriate; color must not be the only state signal. Reduced-motion removes transitions. No animation is required by this base.

## Adoption

Decide audience and tone; approve or replace typography, palette, spacing, density, radius and motion; document actual assets and rights; verify key screens in the host application. Extend components only when a repeated use case exists. Record changes and approval status in DECISIONS.json. Keep this proposal label until decisions are approved. This specimen is not a completed production accessibility audit.

[Import instructions](../docs/CLAUDE-DESIGN.md) · [CSS](tokens.css) · [React examples](components.tsx) · [HTML specimen](example.html)
