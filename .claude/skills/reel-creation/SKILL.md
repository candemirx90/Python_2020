---
name: reel-creation
description: Make a vertical short video (Instagram reel) for the channel from start to finish - idea, sourced facts, script, picture alternatives, 3D or motion graphics, voice, music, sound effects, captions, cover, closing scene, licence check, checks, caption and credits. Use when the user asks for a new reel, a new version of a reel, a cover, a closing scene, sound or model alternatives, an Instagram caption, or asks whether something is free for commercial use in a reel.
---

# Reel creation (v3)

The channel explains how things work, in plain language, for people with no technical background. Every reel should teach **one** thing the viewer can remember or use.

**Every reel has these three fixed parts**, so the channel looks the same each time:

1. **Cover:** a tilted title band at the top and a big question at the bottom.
2. **STEM page:** the science and engineering objects around the gear, right after the takeaway.
3. **Last page:** Follow for more, Like it, Send to friends.

If a film the user brings is missing one of them, add it and say so. How they look and how to make them: "Fixed parts" below.

## Rules that always apply

1. **Never invent facts, numbers or sources.** No source, no claim.
2. **Everything must be free for commercial use**, checked at the source before it is shown as an option. Educational use doesn't make other people's work free.
3. **Ask before using any paid service.**
4. **Never overwrite.** Every finished film gets a new version number.
5. **Show pictures before big choices.** Offer numbered alternatives and let the user pick. For a change to a finished film, send the changed still frame first and wait for a yes before making the film.
6. **Change only what was asked.** Redraw only the scenes that changed.
7. **A reference video is for style only.** Don't reuse its footage, voice or branding.
8. **Keep real places and private people out** unless the user asks for them. Hide number plates and faces.
9. **Show each picture once in the whole conversation.** Before sending or opening any picture or clip, check: has the user already seen it?
   - Opening a file shows it to the user too. **Never open a file that will be sent, or that was sent.** Check with numbers, or open one small test sheet made of *other* frames.
   - Fixed something small in a picture? Send only the corrected picture, not the whole set again.
   - Never put an old, unchanged or already approved picture in a new sheet.
   - **For an added or changed scene, send only that scene as a short clip** with its voice and sound. Send the full film once, after the yes.
10. **Say what you can't check.** Claude can measure sound but can't hear it, so ask the user to listen once before posting.

## Workflow

| Step | Do | Wait for the user? |
|---|---|---|
| 1. Brief | Settle the points below | Only if something important is missing |
| 2. Facts | Find sources, save the links | Only if the facts change the idea |
| 3. Script | Write it with scene timings | Yes |
| 4. Look | Show 3 to 6 numbered alternatives for the main objects and the style | Yes |
| 5. Test frames | Each one different from the pictures already shown in step 4. Draw the cover, one frame of each scene, the STEM page and the last page | Yes |
| 6. Sound | Voice, music, effects. Send short numbered samples for music and key effects | Yes, for a new sound |
| 7. Full film | Draw it in pieces, in the background | No |
| 8. Checks | Run the checklist below | No |
| 9. Deliver | Send the film, a notification, the caption and the credits | No |

If the user says "just make it", choose sensible options, say which you chose, and go on.

### 1. Brief

- What is the one thing the viewer should learn?
- Who is it for, and what everyday situation do they know it from?
- Which exact things are shown or compared? Check unclear technical words: a wrong term changes the whole film.
- How long, and in which language?

If the user gives no format, use 1080 x 1920, 30 frames a second, 30 to 90 seconds, and English.

### 2. Facts

- Prefer manufacturers, standards, textbooks, official statistics and research papers.
- For comparisons, compare exact models, years and conditions, never whole brands. Show the source of each number on screen or in the caption.
- Avoid "X is better" or "X is worse" unless the source says so for exactly that case.

### 3. Script

1. **Hook, first 2 seconds:** the cover lies over the moving problem itself. Never use an empty title page.
2. **Question:** why does this happen?
3. **Explanation:** one idea, a simple picture, and one everyday comparison.
4. **Use it:** what to do, in up to three short steps.
5. **Takeaway:** one to three short lines.
6. **Closing scene:** STEM page, then follow, like, send.

Write for the ear: short sentences, one idea each. Explain a technical name only after the viewer has understood the idea.

### 4 and 5. Look

- **Cover (first frame):** the fixed cover below. The whole subject visible, strong contrast with the background, one eye-catching effect. It must be readable at thumbnail size.
- **On-screen captions:** one to three words at a time, in step with the voice, low in the picture, never over a face or the main object.
- **Labels and arrows:** few, large, with fixed meanings. Green is right or safe, red is wrong or danger.
- **Realism:** use believable materials, light and shadows. People need visible feelings and natural poses, and must behave sensibly: walk on the pavement, follow the road rules.
- **Physics must look right.** Nothing passes through walls, and weight, speed and contact are believable.
- **Effects stay local.** No full-screen flashes.

### 6. Sound

- **Voice:** Kokoro runs offline and is free. Check how names and technical words are pronounced.
- **Music:** below the voice, with energy that fits the audience.
- **Effects:** real recordings sound better than generated ones for impacts, tyres and machines. Slow them down and layer them for weight.
- **Loudness:** the last film measured -12.2 LUFS with a peak of -1.1 dBFS. Keep new films close to that so the channel sounds even.

### 7. Build

Pick the simplest tool that fits, and read its skill first if it is installed:

| Reel type | Tool |
|---|---|
| Realistic 3D story | Three.js (`threejs-*` skills), with Blender (`blender-3d`) for special objects |
| Motion graphics, charts, text | `hyperframes`, `motion-reel` |
| Person talking, with graphics on top | `motion-broll` |
| Cutting, joining, vertical crop, captions | `ffmpeg-skill` |
| Effects and music measurements | `sound-effects`, `music-check` |

What works well for 3D films:
- **Make every frame depend only on its time** (`frame(t)`, with fixed random numbers). Any frame can then be drawn again on its own and matches its neighbours.
- **Draw in short pieces** of about 40 frames, as many at once as there are processor cores, then join them. Keep the pieces.
- **For a change, redraw only the affected pieces**, then join again.
- Keep scene times and captions in one data file, so voice, picture and text stay in step.
- Put surfaces a few millimetres apart. Two at exactly the same level flicker.
- Save sources, scripts and a setup script in the project **before** the session ends, and test that the film can be rebuilt from the project alone.

- **Scenes that blend into each other need pictures past their end.** Draw the few extra frames too, or the old picture shows for a blink.
- **When something is changed inside a see-through object,** compare enlarged stills with the old film. Traces of the old part are easy to miss.

**Working example to copy from:** `videos/mystery-scrape-realistic/`, if the project has it. Useful parts are `build/` (setup, pieces, redraw, join, check) and `render.py` (captions and labels). The frame counts, file names and paths inside belong to that film, so adjust them.

## Fixed parts: cover, STEM page, last page

Paths below start at this skill's own folder. The parts are ready to use; only the words and times change.

### Cover

| Place | What | Example |
|---|---|---|
| Top, red band, white letters | The topic, 1 to 2 words | CASTER ANGLE |
| Top, black band under it, yellow letters | What the reel does | EXPLAINED |
| Middle | The problem, clear to see, with one effect: a red ring, sparks or a sound word | the leaning wheel in a ring |
| Bottom, white line and large red line | A short question the viewer asks themselves | IS THIS WHEEL / BROKEN? |

- The band is tilted 3 degrees, runs across the whole width and ends about 580 pixels from the top. Nothing important may lie under it.
- It stays for about 1.6 seconds while the picture moves and the voice is already talking.
- The question stands where the captions go, so the captions start when the cover is gone.
- The question must be honest: the reel has to answer it.

```
python scripts/cover.py FRAME.png cover.png "CASTER ANGLE" "EXPLAINED" "IS THIS WHEEL" "BROKEN?" --ring 482 1050 235 335
```

`--ring` is centre and half width and height; leave it out if there is another effect. `--q` moves the question up or down. For the film, import `layer()` from the script and lay it over the first frames, fading out at the end.

### STEM page and last page

One scene of about 7.5 seconds on the dark blue background, straight after the takeaway:

| Seconds | On screen | Voice |
|---|---|---|
| 0 to 1.6 | STEM page: gear in the middle; microscope, satellite, DNA, abacus, robot, nut and bolt, set square, tools around it | "Curious about how things work?" |
| from 1.85 | Follow for more (blue) | "Follow for more technology explained." |
| from 4.99 | Like it (pink heart) | "If you liked this one, hit like," |
| from 5.55 | Send to friends (yellow paper plane) | "and send it to your friends." |

```
python scripts/closing.py still last.png 7.2
python scripts/closing.py film closing.mp4 7.467 1.85 4.99 5.55
```

The last three numbers are the seconds at which the voice says follow, like and send. Measure them in the new voice recording, so each button appears with its word. The film has no sound; add voice, music and a soft pop per button.

**Licences of these parts** (texts are in the folders): objects are Noto Emoji by Google (SIL OFL 1.1 / Apache 2.0), icons are Phosphor Icons (MIT), letters are Poppins (SIL OFL 1.1). All may be used commercially. Pinned comment: "Objects in the closing scene: Noto Emoji by Google. Icons: Phosphor Icons (MIT)."

## Licences

Record these for every model, picture, sound, font and piece of music **when you add it**: link, maker, licence, date, changes made. Save the licence text with the file.

| Licence | Use it? | Credit |
|---|---|---|
| CC0, public domain | Yes | Not needed |
| MIT, Apache 2.0, SIL OFL | Yes | Keep the licence text with the files; add a caption credit if unsure |
| CC BY 4.0 | Yes | **Required:** title, maker, link, licence, changes |
| CC BY-SA | Avoid: sharing adapted work brings conditions | Required |
| CC BY-NC, "personal use", "editorial only" | **No** | |
| CC BY-ND | **No**, if it is changed in any way | |
| No licence stated | **No** | |
| Site's own licence (stock music, stock video) | Only after reading that licence | As it says. Often the file itself may not be passed on, so keep it out of a public project |

- **Good places to start:** Poly Haven and ambientCG (surfaces, light, models), Freesound (filter by CC0), Sketchfab (check each model), Kenney (CC0). Licences on Freesound and Sketchfab differ from file to file.
- **Check that the uploader really made it.** Famous characters, game parts and exact copies of branded products are warning signs even under a free licence.
- Say clearly what was read at the source, what was only seen in a search result, and what couldn't be opened. It is a plain reading, not legal advice.

### Brands, products and real companies

- **Names in plain text** to refer to a company's own product are very probably fine when used honestly.
- **Logos:** avoid them. The name is enough.
- **Photos** found through a search, in shops or on other channels: not without permission.
- **Press photos:** only after reading that company's rules. Many are for journalists.
- Best look: one neutral, unbranded model for every brand, changing only what is compared.
- Add "Independent educational comparison. Not affiliated with or endorsed by any company named."
- Paid or sponsored posts and adverts need a fresh check.

## Checks before delivery

- [ ] Length, size, frame rate and frame count are right, and the file plays to the end.
- [ ] Loudness and peak are close to the last film. The voice is louder than the music.
- [ ] No unwanted jumps, black or frozen pictures, or flicker.
- [ ] The cover, the STEM page and the last page (follow, like, send) are there. The voice says the same words as the last page, and each button appears with its word.
- [ ] Stills from every scene were looked at: hands, feet, contact points, text, spelling.
- [ ] Captions match the voice and cover nothing important.
- [ ] Every fact has a source. Every file has a licence record.
- [ ] Compared with the last version, only the requested parts changed. The approved still frames match the film.
- [ ] Nothing about to be sent was already shown in this conversation.
- [ ] The film, sources and README are saved and pushed.

## Deliver

1. Send the film itself, with a notification.
2. Say briefly what is new, what was checked and what couldn't be checked.
3. Give the caption and, if needed, a comment to pin, each ready to copy:

```
[Hook as a question] [1-2 emoji]

[One surprising line.]

[The explanation in 2-4 short sentences.]

[How to use it:]
✅ [Step 1]
✅ [Step 2]
✅ [Step 3]

[A question that is easy to answer] 👇
[Who should they send this to?]

#[5 fitting hashtags]

[Credits: what, maker, licence, link]
[Full titles, links and changes: pinned comment]
```

Put long credits in the pinned comment and keep a short credit in the caption. Remind the user to choose the cover frame, pin the comment straight away and leave it up, and turn on Instagram's AI label if the voice or pictures are computer-made.

## Working with the user

- Use plain words and short messages. Answer in the language the user writes in.
- Before a long step, say how long it takes and what comes next.
- If a request can mean two things, ask one short question before drawing anything.
- When the user dislikes something, find out which part. A picture with a mark on it shows exactly where.
- Once something is approved, keep it in later versions unless the user asks to change it.
