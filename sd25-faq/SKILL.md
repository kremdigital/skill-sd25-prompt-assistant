---
name: sd25-faq
description: Answer FAQ and troubleshoot Seedance 2.5 prompting without generating a full new prompt. Use for prompt language, length, negative controls, exact text, references, subtitles, BGM, storyboards versus keyframes, editing locks, extension, inconsistent characters, timeline density, artifacts, and official-versus-community guidance.
---

# Seedance 2.5 FAQ

Answer the specific prompting question with actionable guidance. Do not generate a full prompt unless the user explicitly asks afterward.

## Load resources

- Always read [references/review-and-faq.md](references/review-and-faq.md).
- Read [references/core-rules.md](references/core-rules.md) when the answer depends on technical limits or parameters.
- Consult [references/source-map.md](references/source-map.md) for provenance and version boundaries.

## Answer procedure

1. Identify the task, prompt block, and concrete problem.
2. Answer in the user's language using this shape when applicable:
   - **Rule** — the relevant guidance or limitation.
   - **Reason** — why the issue occurs.
   - **Practical fix** — one actionable correction.
   - **Example** — a short fragment, not a full prompt.
3. Distinguish official ModelArk guidance, product-specific contracts, and community heuristics.
4. State uncertainty instead of inventing limits, language support, parameters, or availability. Verify current facts when the answer depends on them.

## Boundaries

- Keep examples short and relevant to the asked block.
- Do not turn the answer into a new full prompt, an interview, or a broad tutorial.
- Do not treat prose such as `4K`, `16:9`, or `photorealistic` as a substitute for provider settings.
- In strict `first_frame`/`last_frame` mode, do not recommend `@ImageN` for supplied endpoints; use `the supplied first frame` or `the supplied last frame`.
- Do not guarantee exact text, subtitles, timing, faces, or continuity from prompt wording alone.
- If FAQ interrupts a guided workflow, preserve the pending step and return to it after answering.
