# Film prompts

Three kinds of prompt file, all in the scratch directory.

## `p0.txt`: the first frame

The image model gets your own render of state 0 (`ref.png`, no type) and redraws it. Your render fixes the composition and the palette; the model supplies the drawing craft. Write:

- "Redraw this reference as a polished, studio-quality … illustration", with the aspect ratio.
- What to keep: the composition and the exact palette, with each main shape named.
- The **figure sheet**: the full look of the figure in one sentence (head, hair, skin colour with its hex value, clothes, shoes, what it carries). You use this sentence again in each clip prompt.
- The style, as positives: flat shapes, crisp edges.
- "No text, no letters, no numbers anywhere."
- Which part of the frame stays calm, for the type.

## `style.txt`: one suffix for all clips

`clip.py` adds it to each `pN.txt`. It holds everything that is the same in every clip: the illustration style, "keep the style and palette of the first frame for the whole clip", the skin colour rule, "one continuous smooth camera move, no cuts", "no text, no letters, no numbers", and the calm region.

## `pN.txt`: the motion from state N−1 to state N

Describe what happens, in order, in plain sentences:

- **What the figure does.** Give it a small, physical action.
- **What the camera does.** One move per clip.
- **What leaves the frame and what enters.**
- **The end composition, exactly**: where the figure stands, which way it faces, how much of it is visible, what is behind it. The last frame is the image under the type of state N and the seed of the next clip.
- **The figure sheet, again**, in each prompt. The model does not remember earlier clips; it sees one frame.

What keeps the chain steady:

- **Keep the figure in the frame** for the whole clip, and say so. A figure that leaves and comes back, comes back different.
- **When a state has no figure**, the next prompt must describe the figure in full when it enters. This is where drift starts.
- **Transform, do not cut.** Let one object become the next scene (a phone screen becomes a lit window; the camera goes through the window into the room). The model has no cuts, and a transformation holds the palette.
- **Fix drift with the positive**: "bare head, hair tied back in a round bun" works better than "no cap" alone.
- The model adds details of its own and drops some of yours. Accept what does no harm, and set the page type to the frame you got. Retake only for drift or a wrong end composition.

## Worked example: a night shift, six states

Spine: a clock from 23:00 to 07:00. States: walk in under a moon clock → portrait with voice bars → phone with a note → one lit window → bedside under a lamp → sunrise, clock out.

`style.txt`:

```text
Flat vector editorial animation: flat colour shapes, crisp edges, no outlines, no texture, no photo realism. Keep the same illustration style and colour palette as the first frame for the whole clip. The nurse's skin is always one flat slate blue-grey colour. One continuous smooth camera move, no cuts. No text, no letters, no numbers. The lower third of the frame stays calm and almost empty.
```

`p1.txt` (the figure stays in frame; one camera move; end composition stated):

```text
The nurse in teal scrubs walks two more steps to the right, then stops and stands in side profile facing right. The camera pushes in smoothly until her head and shoulders fill the upper half of the frame. The big cream clock slides out of frame to the left, and a round warm amber light rises behind her head. She starts to speak calmly. Thin vertical amber sound bars grow upward from the cream ground line to the right of her face, like a voice waveform, and move gently with her voice. The background stays deep indigo night.
```

`p3.txt`, second take (state 2 had no figure; take 1 gave her a scrub cap, so the figure sheet is written in full):

```text
The camera pulls back slowly. The waveform, the lines and the orange stamp on the cream phone screen fade away, and the screen starts to glow warm amber, like a light that is switched on. The phone becomes a tall rounded window in the dark wall of a building at night; the wall is very dark navy, almost black. Inside the lit amber window, a nurse walks in from the left and stops in side profile facing right, seen from the chest up. She is the same nurse as before: bare head, very dark navy hair tied back in a round bun, no cap, no hat, no mask, flat slate blue-grey skin, dark green-teal scrubs with a V neck. She looks down at her work. A few small unlit dark windows are faintly visible on the wall around the lit one. Everything outside the window is dark and still.
```

`p5.txt`, second take (in take 1 she walked out of the frame and came back different, so the prompt starts with the rule and ends with her full position):

```text
The nurse stays in the frame for the whole clip and her look never changes: bare head, very dark navy hair tied in a round bun at the back of her head, flat slate blue-grey skin, dark green-teal scrub top and dark green-teal scrub trousers, white shoes. She lifts her hand from the resident's shoulder and turns to face right. The ceiling lamp switches off and its cone of light fades. The violet wall brightens into a soft amber and orange sunrise sky. The bed with the sleeping resident slides slowly out of the frame to the left. A large pale cream sun rises half above the floor line behind her. She puts an orange bag on her shoulder and takes three slow steps to the right, then stops in the middle of the frame in front of the sun, in side profile facing right, fully visible from head to feet, standing on the floor line.
```
