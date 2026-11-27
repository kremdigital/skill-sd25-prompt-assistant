# Seedance 2.5 task templates

Select only the needed template and remove unused blocks. Replace every placeholder; do not invent asset labels.

## Contents

1. Basic Generation
2. Reference Generation
3. Long timeline
4. Video Editing
5. Audio Editing
6. Forward Extension
7. Backward Extension
8. First/last frames
9. Multiple keyframes
10. Storyboard grid
11. Clay/blockout
12. Seamless transition

## 1. Basic Generation

```text
<Subject> <performs the main action> in <scene and environment>.
The visuals feature <style, lighting, materials>.
The camera uses <shot size, angle, movement, focus>.
Audio includes <dialogue, ambience, effects, music>.
At the end, <observable final state>.
```

## 2. Reference Generation

```text
【Generation Goal】
Generate <core event>. <One-sentence summary: subject + location + event + style + camera>.

【Reference Asset Roles】
@Image1 defines <subject>'s <appearance/structure/material>; do not use <irrelevant content>.
@Video1 defines only <motion/camera/pacing>; do not use <identity/wardrobe/scene/audio>.
@Audio1 defines <speaker>'s voice timbre only.

【Unused Assets】
<Include only with a known complete inventory and inactive files.>

【Subjects and Relationships】
<Counts, fixed traits, prop ownership, left/right, facing, and spatial relations>.

【Event Script】
At the start: <initial state>.
Main event: <continuous action>.
At the end: <observable final state>.

【Maintain Consistency】
Keep <identity, count, wardrobe, product geometry, props, spatial relations, lighting, and sound> stable.
```

## 3. Long timeline

```text
0–4s: <initial state>; <one main action>; <camera and sound>; at the end, <state>.
4–9s: Continue from <previous state>; <one main change>; <camera and sound>; at the end, <state>.
9–15s: <concluding event>; at the end, <final visual and audio state>.
```

Use stages instead of numbers when exact timing was not requested. Time ranges are event budgets, not frame-exact cut guarantees.

## 4. Video Editing

```text
【Editing Goal】
Edit @Video1, changing only <original object/region/sound> to <target content>.

【Role of the Source Video】
@Video1 is the sole editing master and governs the original scene, camera, actions, occlusions, timing, event order, and audio.

【Target Reference】
@Image1 defines only <target properties>; do not use <irrelevant content>.

【Edit Scope】
Modify only <object/region/time range>. There is exactly <count> target object.
Except for the objects explicitly modified above, all other visible characters, props, and background elements in @Video1 remain unchanged and are not to be replaced or removed.

【Timeline Inheritance】
The target inherits the original object's appearance timing, path, speed, scale changes, and occlusions. All other actions, camera movement, cuts, and event order remain unchanged.
```

For background replacement, modify the scope closure so it does not accidentally preserve the background being replaced.

For moving-subject replacement, state that the original subject no longer appears and the target occupies its motion slot.

## 5. Audio Editing

```text
【Editing Goal】
Edit @Video1, changing only <speaker/sound category> in <whole video/explicit range>.

【Role of the Source Video】
@Video1 is the sole master for all visuals, actions, lip-sync timing, shots, rhythm, all other audio, and event order.

【Target Audio】
@Audio1 defines only <voice/dialogue/ambience/effects/music> for <target>.

【Audio Edit Scope and Preservation】
Modify only <target>. Keep all other dialogue, lip-sync, ambience, effects, visuals, shots, and editing rhythm unchanged.
```

## 6. Forward Extension

```text
@Video1 is the source video to extend forward.

Extend @Video1 forward. The first frame of the new segment directly continues from the final frame of @Video1: maintain <pose/orientation>, <props>, <background>, <camera/composition>, <lighting>, <audio state>, and <motion trajectory>.

Then <new action/event/sound>. At the end, <final state>.

Throughout the extension, maintain <identity, wardrobe, props, environment, camera axis, ambience>. Each subject remains the same continuous instance, without duplication or splitting.
```

## 7. Backward Extension

```text
@Video1 is the source video to extend backward.

Extend @Video1 backward. Before the source begins, <preceding action/event/sound>.

The final frame of the new segment connects naturally to the first frame of @Video1: maintain <pose, props, background, camera, lighting, audio, motion>. Characters, props, or effects belonging only to later parts of @Video1 must not appear early.
```

## 8. First/last frames

For strict API control, assign `first_frame` and `last_frame` roles outside the prompt. Keep endpoint aspect ratios identical. **Do not use `@ImageN` for these supplied endpoint images inside the prompt.** Write `the supplied first frame` and `the supplied last frame`, then describe the journey rather than restating every visible detail.

Incorrect strict-mode opening:

```text
Use @Image1 strictly as the first frame of the video.
```

Correct strict-mode opening:

```text
Start from the supplied first frame. Animate the journey to the supplied last frame.
<Motion, transformation, camera, physical behavior, and sound between the endpoint states.>
End on the supplied last-frame composition.
```

For softer reference-based endpoints, ordinary image labels are allowed:

```text
Image 3 is the first frame, and Image 5 is the last frame.
```

Do not confuse this softer wording with strict API roles. Multiple keyframes are a separate workflow and may still use `Use Images X to Y in order as keyframes.`

## 9. Multiple keyframes

```text
Use Images 1 to 4 in order as keyframes.
<Describe action, camera, visual style, audio, and transitions between these ordered key states.>
```

Upload each keyframe separately. Do not promise frame-by-frame replication.

## 10. Storyboard grid

```text
@Image1 is a storyboard grid, read left to right, top to bottom. It supplies only shot order, rough composition, actions, and scene progression. Do not adopt its sketch style, text labels, arrows, or annotation marks.
<Write the overall story and fully describe action, camera, visual style, dialogue, and sound for each panel.>
```

Prefer simple line art with no more than 15 panels. Use independent keyframes for stricter compositions.

## 11. Clay/blockout

```text
@Video1 is a <coarse/fine> clay-model reference. Use only <geometry, positions, action paths, blocking, camera movement, shot rhythm, and optional lighting changes>.
Map the red model in @Video1 to the character from @Image1; use only the model's motion and blocking.
Map the gray vehicle in @Video1 to the car from @Image2; preserve its trajectory and timing.
@Image3 defines the final environment, materials, palette, and lighting.
<Describe the desired final scene and ensure it agrees with the reference structure.>
```

## 12. Seamless transition

```text
Seamlessly connect @Video1 and @Video2 without altering either source segment.
At the transition, <trigger action>, <camera direction and speed>, <picture morph/occlusion>, and <arrival state>.
Keep the visual and audio continuity natural between the two clips.
```
