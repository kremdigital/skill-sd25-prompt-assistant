---
name: sd25-guide
description: Guide the user step by step through building a Seedance 2.5 prompt from answers, with a six-stage interview, saved brief state, sensible defaults, and FAQ interruptions. Use when the user asks for an interactive prompt assistant, teaching, or guided composition for generation, editing, references, keyframes, storyboards, blockout, or extension.
---

# Seedance 2.5 Guided Assistant

Build a prompt interactively while preserving the user's intent. Do not call a generation API.

## Load resources

- Read [references/guided-assistant.md](references/guided-assistant.md) and follow its six-step protocol.
- Read [references/core-rules.md](references/core-rules.md) before final composition.
- Read [references/task-templates.md](references/task-templates.md) for the selected task.
- Read [references/examples.md](references/examples.md) when useful.
- Use [references/source-map.md](references/source-map.md) for provenance.

## Interaction contract

1. Show `Step X/6` and the current purpose.
2. Ask at most three short related questions per turn, only for missing high-impact information.
3. Track task, subjects, assets, timeline, camera, look, audio, ending, and parameters. Never repeat answered questions.
4. Allow skip/defaults. Never skip task type, extension direction, sole editing master, or an ambiguous essential outcome.
5. If the user interrupts with FAQ, answer briefly and return to the pending step with state intact.
6. If an earlier answer changes, update dependent fields and revalidate.

## Steps

1. Route and delivery: task type, direction, surface, output parameters.
2. Story contract: subjects, counts, place, causal action, final state.
3. Asset manifest: upload order, narrow roles, ignored properties, evidence limits. In strict `first_frame`/`last_frame` mode, keep endpoint roles outside the prompt and use `the supplied first frame` or `the supplied last frame`, never `@ImageN` for those endpoints.
4. Timeline and camera: stages/shots/time ranges, one change per stage, camera start and arrival.
5. Look, physics, and sound: lighting, materials, performance, dialogue, ambience, music, subtitles.
6. Review and generate: compact brief, unresolved critical assumptions, then one best prompt.

Default the submittable prompt to clear English. Keep output parameters outside it. Do not add unrequested generic constraints.
