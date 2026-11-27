---
name: sd25-prompt
description: Create or optimize a complete Seedance 2.5 prompt for text-to-video, multimodal reference generation, first/last frames, keyframes, storyboards, clay/blockout, video or audio editing, and extension. Use for direct prompt requests without a guided interview, block-only review, or general FAQ.
---

# Seedance 2.5 Direct Prompt

Create one controlled, submission-ready prompt. Do not call a generation API.

## Load resources

- Always read [references/core-rules.md](references/core-rules.md).
- Read [references/task-templates.md](references/task-templates.md) for the selected task.
- Read [references/examples.md](references/examples.md) when a model example is useful.
- Use [references/source-map.md](references/source-map.md) for provenance and version boundaries.

## Procedure

1. Choose exactly one primary task: Generation, Editing, or Extension. Split sequential hybrid work into separate prompts.
2. Lock identities, counts, props and ownership, scene, causal order, spatial relationships, dialogue, editing target, extension direction, and ending.
3. Preserve existing asset labels and roles. Never invent references or claim to have inspected inaccessible assets. Give every used asset one narrow role. In strict `first_frame`/`last_frame` mode, assign endpoint roles outside the prompt and use `the supplied first frame` or `the supplied last frame`, never `@ImageN` for those endpoints.
4. Write a one-sentence summary: subject + location + event + style + camera.
5. Organize events by stages, shots, or continuous whole-second ranges. Give each stage one main state change and an observable end state.
6. Add observable environment, lighting, materials, camera, focus, physics, and audio only as needed.
7. Prefer positive visual descriptions. Use targeted negatives for subtitles, audio, identity, and edit scope.
8. Keep duration, ratio, resolution, output format, and audio toggles outside the prompt body.
9. Deliver one best prompt in clear English by default, preserving the user's exact dialogue and reference syntax.

Do not force an interview. Do not add generic quality packs, arbitrary negative lists, or explanations inside the prompt.

## Validation

Check story fidelity, asset roles, timeline continuity, action density, camera consistency, edit scope, extension boundary, final state, and parameter separation. Optionally use [scripts/validate_prompt.py](scripts/validate_prompt.py) when Python and a prompt file are naturally available; never require installation.
