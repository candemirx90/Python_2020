---
name: reel-weekly
description: Run the channel's weekly reel rhythm - propose three sourced reel ideas, wait for one to be chosen, then make the film with only two approvals. Use for the Monday idea task, for "bu hafta ne çekelim", "3 reel konusu öner", "give me reel ideas", and when the user answers such a list with a number.
---

# Weekly reel

The aim is fewer rounds of corrections. Decide everything about words and pictures while it is still a script or a still frame.

Talk to the user in simple Turkish, with no technical words. Reels are in English unless they ask otherwise. `../reel-creation/SKILL.md` holds the channel's rules and always wins over this file.

## Step 1: three ideas

1. Read `FILMLER.md` and `KONULAR.md` at the top of this branch. Do not repeat a finished film or an idea from the last eight weeks, unless the user asks for it.
2. Pick three everyday questions from three different fields (home, body, nature, sky, food, materials, vehicles and so on). Each must teach one thing, be easy to show, and need no special knowledge.
3. Check each answer in at least one source you opened yourself. No source, no idea. Say so if you only saw a search extract.
4. Write, for each idea:
   - the cover question
   - the answer in two simple sentences
   - why people would watch it, in one sentence
   - what we would see
   - source link
   - work: easy, medium or hard
5. Say which one you would choose and why, in one sentence. End with: "Hangisini yapalım? 1, 2 veya 3 yaz."

Before sending the list, add the three ideas to `KONULAR.md` as "önerildi", commit and push to `claude/reel-studio`. If the push is refused, say so in one sentence and go on.

Then stop. Make no pictures, voice or film, and change no other files.

## Step 2: first approval, script and stills together

After the user picks a number, mark it "seçildi" in `KONULAR.md` and follow `reel-creation` up to its test frames. Send in **one** message: the script with timings, the cover, one still per scene, and short music samples. Ask for all changes at once.

## Step 3: second approval, short draft

Send a small, low-quality draft of the whole film with the real voice. Ask about timing and sound. Only then draw the full film.

## Step 4: deliver

Run every check in `reel-creation`. Then send the film, the description and the comments to pin, ready to copy. Save everything in `videos/<film-name>/`, add a line to `FILMLER.md`, mark the idea "film oldu", and push to `claude/reel-studio`. Say what you could not check, and remind the user to listen once and to decide about Instagram's AI label.

Never post to Instagram, and never use a paid service, unless the user asks for it in that conversation.
