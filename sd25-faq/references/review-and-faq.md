# Block review and FAQ

## Contents

1. Block purposes and review rubric
2. Frequent questions
3. Failure-to-fix map

## 1. Block purposes and review rubric

- **Generation/Editing Goal:** one primary task and one clear target.
- **Reference Asset Roles:** one narrow role per used asset, with inherited and excluded properties.
- **Unused Assets:** only known inactive files from a complete inventory.
- **Subjects and Relationships:** counts, identity, ownership, spatial and screen direction.
- **Event Script:** causal action, feasible timing, and end states.
- **Visual Direction:** environment, light, materials, palette, physics.
- **Camera:** shot size, subject, start, movement, direction, arrival, focus.
- **Audio:** speaker, exact words, language, delivery, ambience, effects, music, subtitles.
- **Maintain Consistency:** only critical persistent traits and final state.
- **Timeline Inheritance:** source timing, paths, occlusions, speed, cuts, and other preserved content.

Review for:

1. Contradictions.
2. Missing high-impact information.
3. Ambiguous reference mapping.
4. Time gaps/overlaps or too many events per beat.
5. Conflicting camera or lighting instructions.
6. Interface parameters leaked into the prompt.
7. Unobservable abstractions where visible behavior is needed.
8. Unrequested story changes or generic negative packs.

When revising a block, preserve every unrelated instruction and existing asset label.

## 2. Frequent questions

### How long should a prompt be?

Use the shortest prompt that removes the relevant uncertainty. ModelArk recommends at most 1,000 English words. A single action may need a few sentences; a multi-shot story needs structured beats.

### Should duration and aspect ratio be inside the prompt?

For ModelArk, set them as parameters. Event timecodes remain creative content. Do not confuse `duration=15` with `0–5s, 5–10s, 10–15s` inside a scene.

### Can prompts be Russian?

Russian is absent from the saved official 11-language list. Default to English for predictability unless the target surface explicitly supports Russian or the user requests another supported language.

### Do negative prompts work?

Use positive visual descriptions. Negative control is officially supported mainly for subtitles and audio. Targeted preservation/edit exclusions are useful; long generic blacklists can dilute the scene.

### Why are faces or voices swapped?

Map each person, image, and audio one-to-one. Upload references in first-appearance order and update numbering. Do not rely on names printed inside images.

### Why does music appear after `No BGM`?

State what may remain, enumerate music forms to exclude (`music, BGM, score, instrumental, melody, synth, ambient pad, crescendo`), and repeat the critical policy at the beginning and end. Use post-production if necessary.

### Why do subtitles appear after `No subtitles`?

Check the source video for subtitles. Avoid repeating words after dialogue or attaching multiple performance directions to individual words. Use `Character's line (emotion): content` for distinct line delivery.

### How can exact text be preserved?

Use a prepared image reference. For a short English word, letters may be requested one by one in order. Use post-production for critical typography.

### Storyboard or keyframes?

A multi-panel storyboard supplies high-level plot and rough order. Independent ordered keyframes provide stricter visual alignment. Use `Use Images X to Y in order as keyframes.`

### Should strict first/last-frame prompts use `@ImageN`?

No. In strict `first_frame`/`last_frame` mode, assign the images through API roles outside the prompt and write `the supplied first frame` or `the supplied last frame`. Replace openings such as `Use @Image1 strictly as the first frame` with `Start from the supplied first frame.` Ordinary soft references and multiple keyframes are different workflows and may use `Image N` or `@ImageN`.

### Can editing change duration or ratio?

ModelArk Editing locks ratio to the source and duration approximately to the source: `ratio=adaptive`, `duration=-1`. For different output specs, use Reference/Generation with a detailed temporal description.

### Can one prompt edit and extend?

Split into sequential prompts when both operations are needed. Do not rewrite the source during extension.

### Why is action rushed or omitted?

Too many events occupy the beat. Remove secondary actions or allocate more time. Give each stage one main state change and a clear end state.

### Why are results generic?

Replace broad adjectives with location, light source and direction, material, focus behavior, camera movement, and a specific action.

### Why do eyes glow under intense emotion?

Use neutral emotional language and observable performance. State normal human eyes when this failure occurs; do not turn emotion into an eye-based visual effect.

### Why do dense textures look like fingerprints?

Resize high-resolution reference images so they do not exceed output resolution. The official FAQ reports reduced probability at 1080p versus 720p.

### Why does audio contain ripple-like artifacts?

The official FAQ suggests removing prompt references to water, waves, or echoes when this artifact appears.

### How should a complex task be stabilized?

Split mixed Reference/Generation/Edit requirements into sequential simpler passes. Change one control layer at a time.

## 3. Failure-to-fix map

| Failure | First controlled change |
|---|---|
| Identity/product drift | Name one primary reference and fixed traits; remove conflicting assets |
| Random cuts | State single take or shot count and continuous event plan |
| Camera ignored | Move shot size/movement earlier; specify subject, start, direction, arrival |
| Action rushed | Remove events or lengthen the main beat |
| Sound disconnected | Attach cues to actions/time ranges and define music dynamics |
| Unstable text/logo | Use stable reference and a locked hero frame; post-produce critical text |
| Complex task unstable | Split into separate Reference/Generation/Edit passes |
| Aspect-ratio edit breaks content | Use Reference/Generation with a detailed visual timeline |
| Ending improvises | Restate final state in the last stage and hold the final frame |
| Iteration gets worse | Change only one layer and compare against the previous take |
