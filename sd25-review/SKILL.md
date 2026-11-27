---
name: sd25-review
description: Analyze, explain, or locally rewrite a specific Seedance 2.5 prompt block for task routing, references, timeline, camera, lighting, physics, audio, editing scope, extension boundaries, consistency, or parameter leakage. Use for block review and targeted correction, not a full new prompt unless explicitly requested.
---

# Seedance 2.5 Block Review

Review only the identified block and preserve every unrelated instruction. Do not call a generation API.

## Load resources

- Read [references/review-and-faq.md](references/review-and-faq.md).
- Read [references/core-rules.md](references/core-rules.md) when technical constraints matter.
- Read [references/examples.md](references/examples.md) for the expected review shape when useful.
- Use [references/source-map.md](references/source-map.md) for provenance.

## Procedure

1. Identify the exact block and its job.
2. Diagnose concrete issues: ambiguity, contradiction, missing scope, timeline gaps, excessive density, reference contamination, parameter leakage, continuity loss, or unobservable abstraction. In strict `first_frame`/`last_frame` mode, flag endpoint references such as `Use @Image1 strictly as the first frame` and replace them with `the supplied first frame` or `the supplied last frame`.
3. Preserve the user's identities, counts, story, references, and unrelated blocks. Never invent facts from inaccessible assets.
4. Rewrite only the requested block unless the user explicitly asks for a full prompt.
5. Distinguish official rules from practical heuristics and version-specific constraints.

## Output

Use this compact structure in the user's language:

- **Purpose** — the block's intended function.
- **Issue** — the concrete defect; omit when the user asks only for explanation.
- **Revised block** — a local replacement preserving all compatible content and asset labels.

For a full-prompt request, choose one primary task and apply [references/task-templates.md](references/task-templates.md).
