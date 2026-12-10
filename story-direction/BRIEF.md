# Story direction brief (Round Social team calendar, December 2026)

The team calendar shows each Instagram story with only a type and one line ("What it is"). The team says that's too thin to act on. Your job: write fuller direction for every story in ONE brand file, so the designer/poster (Faizan and others) knows exactly what to make and post.

## Input
`story-direction/in_<handle>.json`. Each story has key, date, day, type, what, artwork (absolute path to the finished 9:16 artwork, JPG; for video stories it is the poster frame), video (true = the story is a short video), same_day_posts (the feed post going out that day).

**Open every artwork image with the Read tool before writing its direction.** The direction must match what is actually in the picture: same scene, same on-screen words (copy them exactly as they appear), same empty area for a sticker. Never invent text that contradicts the artwork. If the "what" line names a sticker or link, use it.

## Output
Write `story-direction/out_<handle>.json`: an object keyed by story key, each value:
```
{"goal": "...", "frames": ["...", "..."], "text": "...", "sticker": "...", "post": "...", "tip": "..."}
```
- goal: one short line, why this story exists (what we want viewers to feel or do).
- frames: 1 to 3 items. What the viewer sees, in order, with seconds for video (e.g. "0-3s: ..."). For a single static, one item describing the frame and where the eye goes.
- text: the exact on-screen words already in the artwork, or "No text" ("Already on the artwork" style notes not needed, just the words).
- sticker: which Instagram sticker to add when posting, exact wording/options, and where to place it (use the empty area you see). "None" if none fits. Link stickers: say what page it should open (use the brand's site only if named in the input; otherwise "the shop link in bio").
- post: when/how to post: time of day that suits the content (e.g. "Evening, 7-9pm"), music or no music (describe mood only, e.g. "soft piano, low volume"; never name copyrighted songs), and if a same-day feed post exists, say how this story links to it (e.g. "post 1 hour after the feed post and reshare it as the next frame").
- tip: one practical do or don't for this story.

## Writing rules (the user is strict about these)
- Plain spoken English, grade 3 level, short sentences, active voice, second person ("Add a poll...").
- No long dashes (— or –). No buzzwords, no hype, no hashtags (use plain words).
- Be specific and concrete. No filler like "engaging" or "eye-catching".
- Keep each field short: goal under 15 words, each frame under 30 words, tip under 20 words.
- Don't promise prices, discounts or facts that aren't in the input or artwork.

When done, validate the file parses as JSON and has one entry per input story, then reply with: count written, and any story where the artwork didn't match the "what" line (list key + what's different). Do not edit any other file.
