---
name: content-skill
description: Turns a draft or topic into finished social content by running the storytelling, viral-hooks, dumbify and anti-ai-writing skills in order. Use when the user types /content-skill or asks to turn a text into an Instagram reel, short video script, caption, carousel or post, including Turkish requests such as "reels metnine çevir" or "bunu reel yap".
---

# Content Skill

Runs four skills from this repo as one pass. Read each file when you reach its step:

1. `../storytelling/SKILL.md`: pick the lens, write the first and last line, connect the beats with but/therefore.
2. `../viral-hooks/SKILL.md`: write 3 hook variants with different lever stacks, put the best one in the script.
3. `../dumbify/SKILL.md`: lighten the densest sentences, keep the length variety.
4. `../anti-ai-writing/SKILL.md`: last filter. Spoken subset for the script, full pass for the caption.

## Rules

- **Facts first.** Check technical claims in the draft against a source before polishing them. Correct wrong ones and tell the user what changed and why, with the link. If no source is found, say so. Never invent numbers, events or personal stories.
- **Language.** Write in the draft's language. For Turkish, apply the ideas of the English word lists, not the words, and finish with `../turkish-humanizer/SKILL.md`.
- **Voice.** Keep the user's humour, phrasing and visual notes (e.g. "show the table here"). The draft is the voice sample.
- **Length.** Default to a 45-60 second reel. Use storytelling's budget of about 2 spoken words per second, count the words and state the count.

## Output for a reel

1. A table with two columns: on screen, voiceover.
2. The two hook variants that were not used.
3. Caption and up to 5 hashtags that match what the video covers.
4. Factual corrections with sources, if any.
