# Lessons

Read before every edit. Newest first in each list. Only the user's own feedback goes in the rule lists.

## Every video

| Date | What the user said | Rule |
|---|---|---|
| 2027-01-01 | Restrict Google Drive to one folder and don't sync the rest | Use only `Raw Videos` in Drive; details in `notes/settings.md`, section 9 |
| 2027-01-01 | Never push secrets, credentials or personal details; review each time before commit and push | Read the changes before every commit and push, and never skip `tools/check_private.sh` |
| 2027-01-01 | The video "seems blurry" | Check the raw file's resolution and bitrate first and say if it is a small or compressed copy. Use the sharper picture and export settings in `notes/settings.md`, and avoid big zooms on a low-resolution raw |
| 2027-01-01 | Keep all settings, rules and learnings in .md files | Technical values go in `notes/settings.md`, feedback here, look in the style guide. Update them in the same turn |
| 2027-01-01 | "The most important thing is building hook", engaging from the viewer's side | Plan the hook first. Move the strongest spoken line to second 0, even if it was said later (never change its meaning). Show a question or number the viewer wants resolved, with movement in the first frame, readable with the sound off |
| 2027-01-01 | "Sound quality is not that good", too much background noise | Clean every voice with `tools/clean_voice.py` before cutting. The gap it prints should be about 45 dB or more. Never use one-pass `loudnorm` on a noisy voice: it turns up the noise. **Approved for every future video:** the script's default settings (strength 30), with the finished mix at about -14 LUFS. If a recording can't reach the 45 dB gap, say so instead of quietly changing the settings |
| 2027-01-01 | Use proper sound effect tools | Take effects from earshot (`tools/sound-env/bin/earshot make --sound <id>`), land the loudest point on the action, and keep them 12 dB or more under the voice |
| 2027-01-01 | Free to install or build tools and scripts that save time or tokens | Do it when it helps, keep it in `tools/`, and say what was installed |
| 2027-01-01 | Save free and copyright-free resources for reuse | Log reusable items in `assets/library/README.md` |
| 2026-12-31 | No copyrighted content, b-roll, music or sound | Follow section 1 of the shorts guide, for every format |

## Shorts

| Date | What the user said | Rule |
|---|---|---|
| 2026-12-31 | "English after hook", like reference-1 | Hinglish: Roman Hinglish captions for the hook, then short English |

## Long-form

None yet.

## What the user liked

- 2027-01-01, IMG_1666 v2: the cleaned voice "sounds good"; keep these voice settings for every future video.
- 2027-01-01, IMG_1666 v1: "The output looks good" (cards, captions, colors, layouts).

## To try (Claude's ideas, not approved)

None yet.

## Revision log

Fewer rounds per video means this is working.

| Date | Video | Format | Rounds of changes | Main changes asked for |
|---|---|---|---|---|
| 2027-01-01 | IMG_1666, 100-day challenge | Short | 2 so far (v3 delivered) | v2: cleaner voice, stronger hook, better sound effects. v3: sharper picture |
