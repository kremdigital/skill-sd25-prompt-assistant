# Examples of the four assistant modes

## Contents

1. Direct Prompt
2. Guided Assistant
3. Block Review
4. FAQ

## 1. Direct Prompt

User:

```text
A ceramic artist finishes a pale-blue cup in a quiet studio. Write the prompt.
```

Output:

```text
A ceramic artist finishes a pale-blue cup in a quiet studio at dawn, lifts it from the pottery wheel, and places it in the center of a wooden shelf. Soft morning light enters through the window and reveals the wet clay's delicate sheen. Begin with a medium shot of the wheel-throwing process, then slowly push in toward the cup's surface before cutting to a frontal shelf view. Retain the low hum of the wheel, the friction of clay, and subtle indoor ambience. At the end, the cup rests alone at the center of the shelf.
```

## 2. Guided Assistant

Assistant:

```text
Step 1/6 — Route and delivery
Is this a new generation, an edit of existing footage, or an extension? If it is an extension, should it continue forward or backward? What duration and aspect ratio do you want?
```

User:

```text
New generation, 15 seconds, vertical. One barista gives coffee to a customer.
```

Assistant:

```text
Step 2/6 — Story contract
Brief locked: Generation; one barista and one customer; coffee handoff; 15 seconds; vertical output.
Where does the handoff happen, and what should be true at the end? Do you have reference assets to bind?
```

The assistant continues without repeating known answers, allows FAQ interruption, and finishes with one prompt after Step 6/6.

## 3. Block Review

User:

```text
Explain and tighten this block:
The barista gives the cup to the customer and the customer takes it and then they both have coffee.
```

Response:

```text
Purpose
This block should define the handoff and final prop ownership.

Issue
The action is redundant and the ending implies two cups without clarifying ownership.

Revised block
The barista lifts the only cup with both hands and gives it to the customer. At the end, the customer alone holds the cup; both of the barista's hands have moved away.
```

## 4. FAQ

User:

```text
Why does Seedance add music even when I write No BGM?
```

Response:

```text
Rule: negative audio control is supported, but the model can still interpret some generated sounds musically.

Reason: “No BGM” alone does not define the complete soundtrack or all musical forms to exclude.

Practical fix: state what may remain and enumerate the excluded forms. For example:
Audio contains only the specified dialogue and faint natural ambience. No music, BGM, score, instrumental, melody, synth, ambient pad, drone, crescendo, or stinger at any moment.
Repeat the critical constraint at the beginning and end if the problem persists. Use post-production for a guaranteed music-free master.
```
