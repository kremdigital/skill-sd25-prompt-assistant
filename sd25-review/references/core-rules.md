# Core Seedance 2.5 rules

Condensed from the saved official BytePlus, ByteDance Seed, and Dreamina documentation, current at collection on 2026-11-23. Official ModelArk rules override third-party advice.

## Contents

1. Task routing
2. Story and references
3. Time, camera, visuals, and audio
4. Parameters and technical anchors
5. Language and capability boundaries

## 1. Task routing

Choose one primary task:

- **Generation:** create a new video from text and optional references.
- **Editing:** alter an existing video's specified visual or audio content.
- **Extension:** create a new segment before or after an existing video.

For edit + extension, use sequential prompts. Edit first when the changed content must continue into the extension. Extend only when the original segment stays unchanged.

Do not classify a video input as Editing merely because it exists. Reference videos can supply action, camera, style, or timing for Generation.

## 2. Story and references

Lock a story contract before styling:

- Subject identities and counts.
- Events and causal order.
- Scene, time, weather, and spatial relationships.
- Prop ownership, transfers, and final states.
- Dialogue, sound, and required preservation or exclusions.
- Final visual and audio state.

Asset rules:

- Match numbering to upload order: `@Image1`, `@Video1`, `@Audio1`.
- Distinguish ordinary references from strict endpoint roles. In strict `first_frame`/`last_frame` mode, assign roles outside the prompt and write `the supplied first frame` or `the supplied last frame`, never `@ImageN` for those endpoints. Ordinary soft references and multiple keyframes may use image labels.
- State what each asset supplies and what it must not supply.
- Map people, products, props, and voices individually, not as an ambiguous range.
- Do not rely on names or labels inside reference images.
- Upload subjects in first-appearance order when multi-character mapping fails.
- When a reference already supplies accurate action and camera, inherit those properties without restating them.
- A single-character image must not define two simultaneous named characters.
- List `【Unused Assets】` only with a known complete inventory.
- ModelArk does not accept ordinary direct uploads of real human faces. Use its trusted outputs, preset digital characters, or authorized assets route; do not invent a prompt workaround.

## 3. Time, camera, visuals, and audio

Use `Stage N` for semantic states, `Shot N` for edit structure, or whole-second ranges for pacing. Keep ranges continuous and non-overlapping. Avoid gaps such as `0–3s, 5–8s`. One major state change per stage, with an observable end state. Do not use timestamps for high-frequency actions.

Camera:

- Common terms can be direct: wide/medium/close-up, push in, pull out, pan, track, follow, orbit, tilt, handheld, FPV, dolly zoom, speed ramp.
- Give movement a subject, start, direction, and arrival state.
- Explain niche terms: `Rack focus: the foreground latch softens while the eyes behind it become sharp.`
- Avoid locked tripod + aggressive handheld or single take + multiple cuts in the same beat.

Visuals:

- Name location, light source, direction, hardness, palette, materials, and realism.
- Describe relevant fabric, hair, liquid, smoke, contact, inertia, and weight.
- Prefer positive visual descriptions. Use targeted negatives for subtitles, audio, edit scope, and identity preservation rather than generic blacklists.

Audio notation when needed:

- Music: `()`.
- Sound effects: `<>`.
- Dialogue: `{}`.
- Subtitles: `【】`.

Dialogue pattern: language + optional regional variety/accent + delivery + speaker + exact dialogue. Do not invent accents or extra lines. Bind each speaker and audio role per stage. Keep other listeners' mouths naturally closed when useful.

Exact typography, formulas, logos, and frame-exact timing are not guaranteed by prompt wording. Use prepared reference assets or post-production.

## 4. Parameters and technical anchors

ModelArk Seedance 2.5 at documentation collection:

- Output duration: 4–30 seconds.
- References: up to 30 images, 10 videos, and 10 audio clips.
- Total input video duration: up to 30 seconds; total input audio duration: up to 30 seconds.
- Recommended prompt length: no more than 1,000 English words.
- Editing: `omni_reference_task_type=edit`, `ratio=adaptive`, `duration=-1`; source video 4–30 seconds.
- Extension: `omni_reference_task_type=extend`, `ratio=adaptive`; extension duration configurable.
- First/first-last-frame generation: `ratio=adaptive`; use `first_frame` and `last_frame` roles for strict endpoint control.
- Reference generation: `omni_reference_task_type=reference`; ratio and duration have no special edit locks.
- For editing and extension, MOV input/output is recommended for continuity.

These are platform parameters, not magic prompt words. Third-party surfaces may expose different limits.

Stability recommendations are not hard caps: fewer clearly mapped assets usually work better. Official guidance includes 1–8 image subjects, 1–5 audio/video subjects, 5–10-second subject clips, source videos within 20 seconds for editing, and 1–5 images for image-guided editing.

## 5. Language and capability boundaries

The official list contains 11 native-generation languages: Chinese, English, Spanish, Indonesian, Malay, Thai, Arabic, Portuguese, Vietnamese, Japanese, and Korean. Russian is not listed. Default submittable prompts to English unless the user requests another supported language or the target surface explicitly supports Russian.

Do not promise pixel identity, exact frame timing, flawless text, complete subtitle removal, or perfect continuity. Prompt for the desired result, then note post-production only when genuinely needed.
