---
name: ardoise-models
description: 3D modelling path in ardoise (forma + diavolo + textures). Use before changing show_3d, the forma prompt, textures or shading.
---
# ardoise-models
- forma is GPL-3.0-or-later: run it (jailed with `cell`), never ship, link or commit it. `vendor/` is gitignored.
- Do not rely on defil library shapes (user: that is a gap). `ARDOISE_EXAMPLES` is off by default; setting it sends those scripts to OpenRouter.
- LLM script rules that fixed real failures: parts must touch (joint points + `tube`), never index points (`p[0]`), no `_` prefix (part is not exported), trace side outlines with `extrude2d` instead of stacking boxes, crossing parts share a pivot.
- raylib ignores GLB node transforms and has no lighting: `tools/texture.py` flattens nodes and bakes shading and sheen into COLOR_0. Sheen needs a soft exponent; a sharp one leaves black paint flat black.
- Script model: Haiku is cheap; Sonnet was clearly better on scissors and a car (one sample each) at ~20x the price. Disabling reasoning is rejected by Sonnet (400).
- Expect schematic quality. Realistic objects need ready-made assets, not prompt tweaks.
