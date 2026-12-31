# My style guide: shorts

Built on 2026-12-31 from the four videos in `reference/short/`. Sizes and positions are for a 1080 x 1920, 30 fps video and were measured from frames, so treat them as close, not exact. Font names are free lookalikes, not confirmed matches.

**The style in one line:** a calm, clean talking-head video where every spoken point gets its own simple animated card, with short captions timed to the voice.

## 1. Copyright rules (these come before style)

The reference videos are for study only.

**Never use**
- Any clip, frame, face, voice, music, sound, graphic or script line from a reference video.
- Commercial songs, trending audio, film/TV/YouTube clips, or images found through search.
- Screenshots of news sites, posts or other people's pages. The references do this; we don't.
- Company logos, app icons or profile photos.
- Apple emoji artwork or Apple's San Francisco font in graphics.
- A close copy of one creator's video: same script, same scene order, same signature gag.

**Allowed**
- Footage, photos and voice I recorded myself.
- Graphics, cards, charts and icons drawn from scratch for the video.
- Sounds in `sfx/`. They were synthesized for this workspace and need no credit.
- Music or b-roll made from scratch, or marked CC0 / public domain. Keep the source link and license.
- Fonts under the SIL Open Font License.

**When something is needed but not allowed**

| Need | Do this |
|---|---|
| Show a news story or post | Draw a plain card, state the fact in our own words, name the source in small text |
| Show an app | Draw a generic window, or record my own screen with no third-party media in it |
| Show a brand | Write its name as plain text |
| Emoji | Draw a simple icon, or use Noto Emoji |
| Music | No music by default. Voice and light sound effects are enough |

Licensed music that needs credit (such as CC BY) is still copyrighted, so it is off unless I approve that track.

**Before every export:** list each clip, image, font, sound and track with its origin in the video's `sources.md`. If an origin is unknown, take the item out.

## 2. Layouts

Change layout when the point changes.

| Layout | Use it for | Measurements |
|---|---|---|
| **A. Full face** | Hook, opinion, call to action | Face fills the frame, eyes in the upper third |
| **B. Split** (default) | Explaining with a visual | Card in the top 45%, face below from about y=860. Caption sits on the seam |
| **C. Split with head overlap** | Variation on B | Face panel from y=1200, top corners rounded about 160 px. Head is cut out and rises about 180 px above the panel |
| **D. Card only** | Proof, numbers, a list | Card between y=100 and y=1150, caption at about y=1300-1440, no face |
| **E. Shrunk face** | Introducing a list | Face shrinks to a rounded card, about 500 x 720, heading above and steps below |

## 3. Colors

| Role | Color |
|---|---|
| Main background, warm cream | `#F2EDE5` |
| Alternate backgrounds | white `#FFFFFF`, cool grey `#EEEEEE` |
| Dark background, for serious moments | `#0A0E14` |
| Text | near-black `#0B0B0B`, white on dark |
| **Main accent, terracotta** | `#D27054` |
| Call-to-action box | `#DE7A4E` |
| Step number badge | yellow `#FFCD2D`, black number |
| Text highlighter | light blue `#ABCAEA` |
| Warning or drop | red `#DE423C` |
| Dark card or keyboard | `#3C424E` |
| Card edge glow on dark | blue `#18488A` |

One accent per scene. Red only for bad news.

## 4. Fonts (all free, SIL Open Font License)

| Use | Font | Details |
|---|---|---|
| Main captions, headings, cards | **Inter** | SemiBold to ExtraBold, letter spacing about -3% |
| Emphasis captions | **Playfair Display** Bold Italic (or Instrument Serif Italic) | Capitals on card-only scenes; lowercase for one accent word |
| Hindi (Devanagari) | **Mukta** | SemiBold or Bold. Never fake an italic in Hindi |
| Loud style only | **Anton** | Capitals |

The files are in `fonts/`, each with its license.

## 5. Captions

**Always:** 1-4 words at a time, one line, centered, timed to the voice, never over the mouth or eyes.

| Style | When | Look |
|---|---|---|
| **Pill** (default) | Layouts B and E, and full face | Black Inter SemiBold, about 46 px, on a white box with about 16 px corners, soft shadow. Key term in bold |
| **Dark pill** | Hook only | White text on a black, see-through box, at about y=1570 |
| **Big plain** | Layouts A and C | Inter Bold, about 90 px, no box. Black on light; white with a soft shadow on video. y=890 in C, y=1400 in A |
| **Editorial** | Layout D | Serif italic capitals, about 140 px |

- **Accent word:** at most one per sentence, in terracotta. Pick the word that carries the meaning: a number, a name, the twist.
- **Loud option** (from `reference-4`; only when I ask for it): black background, Anton capitals about 60 px, spoken word turns yellow `#FAFC00`, small icon above. Face in a rounded box under the caption.

**Language**
- **When I speak Hinglish:** the hook is captioned in Roman Hinglish, word for word ("Aaj kal har koi", not Devanagari). After the hook, captions switch to short, simple English that keeps my meaning.
- Switch at the first layout change after the hook, never in the middle of a sentence. The hook uses the dark pill; the English captions use the white pill.
- Each English caption appears while I say the matching Hinglish line. Shorten it, but never add a claim I didn't make.
- Hindi videos use Devanagari.
- Proofread every line. Product names are often misheard ("Claude" became "Cloud").

## 6. Motion

Smooth and quick: fast start, soft landing, no bounce.

| Element | Movement | Time |
|---|---|---|
| Caption | Quick fade in, or straight swap | 0.1 s or less |
| Card entering | Fade and sharpen from blur, with a slight scale up | 0.3 s |
| Card on screen | Slow push in, about 100% to 105% | Whole scene |
| Full face to small card | Shrinks, corners round off, background appears | 0.5 s |
| List items | One at a time as spoken; upcoming ones faint | 0.2 s each |
| Highlighter | Sweeps left to right as the words are said | 0.4 s |
| Outline | Thick terracotta line draws itself around the key phrase | 0.6 s |
| Chart | Line draws, then the key point is circled, then the label pops in | 1.5 s |
| Typing | Letters appear in a window with a cursor | With the voice |
| Tick | Loading ring turns into a green tick | 0.3 s |

Cards have rounded corners (about 24 px), a soft shadow and plenty of empty space. One idea per card.

## 7. Pacing and structure

- **Length:** 35-55 seconds.
- **Something changes every 2-3 seconds.** `reference-2` and `reference-3` average one scene change about every 3 seconds.
- Remove pauses, retakes and filler words.

| Time | What happens |
|---|---|
| 0-3 s | Hook: a bold claim or problem, with something moving from the first frame |
| 3-6 s | Promise: "Here's an easy 5-step setup" |
| 6 s to near the end | One point per scene, numbered if they are steps |
| Last 4-8 s | Call to action: full face, "Comment", then the keyword in a terracotta box |

## 8. Sound

- **Voice settings (approved 2027-01-01, for every video):** `tools/clean_voice.py` with its default settings (strength 30). Don't change the strength or tone unless I ask.
- Voice first: clean, with the finished mix at about **-14 LUFS**, peaks below -1 dB. (`reference-4` is far too loud at -6.5 LUFS; don't copy that.)
- Effects from `sfx/earshot/` (list and volumes: `notes/settings.md`, section 6), well under the voice: whoosh for layout changes, pop for list items, click for cursor or typing, ding for a tick. No more than one every 2 seconds.
- I measured the loudness of the references but did not analyze their music or effects. The sound choices above are recommendations.

## 9. Check before export

- [ ] Every item has a known origin and is allowed by section 1
- [ ] No logos, screenshots, reference footage or commercial music
- [ ] Captions proofread, in sync, and clear of the face
- [ ] One accent color per scene, one accent word per sentence
- [ ] Something changes at least every 3 seconds
- [ ] Facts and numbers on cards are checked
- [ ] 1080 x 1920, 30 fps, about -14 LUFS, exported with the settings in `notes/settings.md`
- [ ] Face looks sharp at full size; if the raw file is under 1080p, I was told

## 10. What came from where

| Reference | What we take |
|---|---|
| `reference-1` (45 s, Hinglish) | Cream background, pill captions, step badges, split layout, shrinking face, keyword call to action |
| `reference-2` (54 s) and `reference-3` (52 s), same creator | Editorial captions, accent word, outline and highlighter, dark scenes, head overlap, fast pacing |
| `reference-4` (34 s) | Loud option only: word-by-word yellow captions, face in a box |
