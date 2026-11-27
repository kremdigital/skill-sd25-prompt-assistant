# Guided Assistant protocol

Use this when the user requests step-by-step help, teaching, or an interactive prompt assistant.

## Contents

1. Interaction rules
2. Six steps
3. Defaults and interruption handling
4. Completion gate

## 1. Interaction rules

- Show `Step X/6` and a short purpose statement.
- Ask at most three short related questions per turn. Ask only for missing information that changes the result.
- Accept multiple answers in one message. Never ask again for information already supplied.
- After each answer, update a compact brief: task, subjects, assets, timeline, camera, look, audio, ending, parameters.
- Offer `continue`, `skip`, and `choose for me` semantics in the user's natural language; do not require literal commands.
- Keep user choices. Do not silently replace them with more cinematic assumptions.
- For a simple task, merge steps rather than forcing a long interview.
- If the user asks FAQ mid-flow, answer it and return to the pending step with state intact.

## 2. Six steps

### Step 1/6 — Route and delivery

Determine:

- Generation, Editing, or Extension? For Extension, forward or backward?
- Target surface if relevant: Dreamina, ModelArk API, or another interface?
- Desired duration, aspect ratio, resolution, and whether output parameters should be listed?

Ask only unresolved high-impact choices. Extension direction is mandatory. Editing requires one source video.

### Step 2/6 — Story contract

Ask for missing essentials:

- Who/what appears, and how many?
- What happens, in what place, and in what causal order?
- What must be true in the final frame?

Lock identities, counts, prop ownership, spatial relationships, exact dialogue, and ending.

### Step 3/6 — Asset manifest

If references exist, inventory them by media type and upload order. For each, ask or infer only from evidence:

- Which subject or element does it define?
- Which properties should be inherited?
- Which content must be ignored?

If assets are inaccessible, preserve the user's labels and roles without claiming inspection. Do not demand references for text-only generation.

When the user selects strict `first_frame` or `last_frame` mode, assign those endpoint roles outside the prompt. Do not write `@ImageN` for the supplied endpoint images; use `the supplied first frame` and `the supplied last frame`. Ordinary references and independent multiple keyframes retain their image labels.

### Step 4/6 — Timeline and camera

Choose stages, shots, or whole-second ranges. Ask:

- Should this be a single take, a few shots, or timecoded beats?
- What is the main state change in each stage?
- Where does the camera start, how does it move, and where does it end?

Check continuity, action density, and ending state. Do not invent precise timecodes merely from an API duration if the user prefers semantic stages.

### Step 5/6 — Look, physics, and sound

Ask only for missing direction:

- Lighting source/direction, palette, materials, atmosphere, realism?
- Dialogue/language/delivery, ambience, effects, music, subtitles?

Convert abstract mood into visible performance and sound cues. Do not add a generic music track, subtitle ban, or quality pack by default.

### Step 6/6 — Review and generate

Show a compact brief and ask for confirmation only when a consequential assumption remains. Then load `task-templates.md`, produce one best prompt, and run the completion gate.

If parameters were requested, list them separately after the prompt. Do not put them into the prompt body.

## 3. Defaults and interruption handling

When the user says to choose:

- Use the shortest reasonable prompt that preserves the stated idea.
- Prefer one main subject, one main action, one coherent visual system, and a clear ending.
- Use conservative camera direction and natural ambience only if needed.
- Mark any consequential assumption briefly outside the prompt; do not invent facts inside it.

When the user says skip:

- Skip optional style or technical detail.
- Never skip task type, extension direction, sole editing master, required identity/count, or final outcome when these are essential and ambiguous.

When the user changes an earlier answer:

- Update that field and dependent fields.
- State what changed in one sentence.
- Revalidate the brief before continuing.

## 4. Completion gate

Before final delivery, confirm:

- Exactly one primary task per prompt.
- Story identities, counts, causality, props, and ending are unchanged.
- Every used asset has one role and existing labels are preserved.
- Every long-video stage has one main change and an end state.
- Time ranges are continuous and feasible.
- Editing has a sole master, edit scope, preservation rule, and timeline inheritance.
- Extension has direction and boundary continuity.
- Dialogue, language, sound, and subtitle policies match the brief.
- Interface parameters are outside the prompt.
- No unsupported claims about inaccessible assets or capabilities.
