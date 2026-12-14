---
name: world-class-designer
description: Design to the bar of a top studio. Broad ideas, a board that a fresh critic scores each round until 9/10, then a fal.ai film that scrubs on scroll.
disable-model-invocation: true
---

# World-Class Designer

Take a brief to design at the **studio bar**: the level at which a top design studio would ship it. You do not judge the bar yourself. A critic with a fresh context does, from a screenshot only.

The design is a story told in **states**. A state is one moment of the story: one image, one line of type.

Five stages. Each stage ends at a checkpoint. Start at the first stage that this conversation has not completed.

## 1. Brief

Ask the user what they want to build, before you write any idea. Ask only the questions that the conversation has not answered, all in one message (use the question tool if you have one), then stop:

- **What is it, and who is it for?** The product, the piece (a year in review, a launch page, an onboarding story), and the person who will see it.
- **Where will people see it?** Phone story, web page, slide, print. This sets the format and the size.
- **What must the person feel or do at the end?**
- **What do you have already?** Real numbers, brand colours and fonts, references that you like or dislike.

Done when you can say in one sentence what the piece is, who it is for, and where it lives. Say that sentence back to the user at the top of the idea list.

## 2. Diverge

List design-language ideas for the brief. **Broad, not deep**: 20 or more ideas, each one a name and one line. Spread them across different families (a metaphor from the user's world, a physical object, a time structure, a print or craft tradition, a type-led system, a data-led system) so that no two ideas are siblings. Write the list and stop.

Done when the user names a direction. Then ask for the **required elements**: the things that must appear. Each required element must appear in a minimum of one state.

## 3. Board

Write the **state table**: 4 to 7 states that tell one continuous story. For each state: its image, its line (a kicker, a hero number or word, a unit), and its position on the spine.

- The **spine** is one device that runs through all states and tells the reader where they are (a clock, a route, a season). It is truthful: the position of each state on it matches its value.
- Each state has one idea. A motif appears in one state only.
- Numbers are the user's real numbers. If there are none, invent sample values and say so in the final report.
- Scenes and text are invented. Private or regulated data (names, records) stays out of the board and out of every prompt, because prompts leave this machine.
- When a human figure stands for all users, give the skin one flat colour that is not a natural skin tone and that fits the palette (a slate blue-grey, for example). Then the figure is every user.

Build the board as one HTML file: all states as cards, side by side, inline SVG, web fonts. Take a screenshot and read it:

```bash
python3 <skill>/scripts/shot.py page board.html board.png --size <W>x<H>
```

Done when every state in the table is on the board and you see no broken layout in the screenshot.

## 4. Critic loop

One round:

1. Take a screenshot of the board.
2. Start a subagent with a fresh context, on the strongest Opus model. Its prompt is [`references/critic-prompt.md`](references/critic-prompt.md), word for word, with the screenshot path filled in. The critic gets the screenshot only: no code, no earlier rounds, no target score. A critic that knows the target or the history moves toward it.
3. Add the round, the score and the top gaps to a score table in the conversation.
4. Fix the gaps in rank order, structure before detail. Read the new screenshot yourself before the next round.

Done when the critic gives 9/10 or higher.

**Plateau**: three rounds in sequence with no new best score. Stop, show the user the score table and the gaps that the critic repeats, and ask: continue, change direction, or go to the film. A plateau usually means the gaps that remain are illustration craft, which code edits do not close and which the film stage redraws.

## 5. Film

Turn the board into a **scroll film**: one continuous generated film that the reader scrubs with the scroll wheel, with HTML type on top. An image model and a video model redraw the illustration, which is the part of the studio bar that code does not reach.

This stage costs money. Before the first paid call, tell the user the number of clips (states minus 1), the models, and the estimated cost with 40% added for retakes. Go on without an answer only if the user already asked for the film in this conversation. Models, key and price lookup: [`references/fal.md`](references/fal.md).

Keep two directories: the **film directory** (the deliverable: frames, clips, page) and a scratch directory outside the project (key file, prompts, reference render).

1. **First frame.** Render state 0 of the board alone, at the film aspect ratio, with no type on it. `first_frame.py` sends it to an image model, which redraws it at studio quality as `frame0.png`. Read `frame0.png`.
2. **Chain.** For each transition N, from 1: write `pN.txt`, then run `clip.py N`. It makes `clipN.mp4` from `frame<N-1>.png` and saves the real last frame of the clip as `frameN.png`, which seeds clip N+1. That is why the cuts are seamless, and why the clips run one at a time. Each call takes some minutes: run it in the background.
   After each clip, read `frameN.png` and compare it with `frame0.png` for **drift**: the figure's hair, clothes and skin colour, the illustration style, the figure still in the frame, the composition of state N. If you see drift, change the prompt and run `clip.py N --retake` before you go on, because each later clip inherits it.
3. **Extract.** `swift <skill>/scripts/extract_frames.swift <film dir> <clips>` cuts the clips into `f/c<clip>_<frame>.jpg`. It prints `perClip`.
4. **Page.** Copy [`assets/scroll-template.html`](assets/scroll-template.html) to `<film dir>/index.html` and replace `CONFIG`. The film has no text, because video models spoil letters; the page carries all type as HTML on top of the canvas. Read each `frameN.png` to decide where its type goes: add a scrim where the frame is busy, and move the kicker to the top where the middle of the frame must stay visible.
5. **Check.** `python3 <skill>/scripts/shot.py film <film dir>/index.html <scratch>/chk --states <n> --card --mids`, then read `sheet.png`. For each state: the type is legible, the type covers nothing important in the frame, the spine label is correct. Fix and shoot again until each state passes.
6. **Report.** Delete the key file. Then tell the user: where the page is, the number of clips billed with retakes included, the estimated cost, which numbers are sample values, what you did not check (real scrolling in a real browser, the cost on the fal.ai dashboard), and that nothing is committed.

How to write `p0.txt`, `pN.txt` and `style.txt`, with a worked example: [`references/film-prompts.md`](references/film-prompts.md). Read it before step 1.

```bash
export FAL_KEY_FILE=<scratch>/fal.key
python3 <skill>/scripts/first_frame.py --ref ref.png --prompt p0.txt --dir <film dir>
python3 <skill>/scripts/clip.py 1 --dir <film dir> --prompt p1.txt --style style.txt
```
