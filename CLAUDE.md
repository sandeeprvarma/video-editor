# Video editor

Shorts and long-form videos, edited in my style. Get better with every video: use what past feedback taught us, and write down what new feedback teaches.

| | Shorts | Long-form |
|---|---|---|
| Raw videos | `raw-videos/short/` | `raw-videos/long/` |
| References | `reference/short/` | `reference/long/` |
| Style guide | `notes/style-guide-short.md` | `notes/style-guide-long.md` (not written yet) |
| Finished videos | `assets/renders/short/<video-name>/` | `assets/renders/long/<video-name>/` |
| Notes per video | `notes/videos/short/<video-name>/` | `notes/videos/long/<video-name>/` |

A video placed directly in `raw-videos/` counts as short if it is vertical, otherwise long.

## When there is a new video

At the start of a session, and whenever I mention a new video, run `tools/fetch_uploads.sh` (copies my phone uploads from Google Drive), then look for raw videos with no finished edit (a video listed in `.sent-to-drive` is finished, even if I deleted its files). Edit each one without waiting for more instructions. If a file is still being copied (its size is changing), wait.

**Long-form:** until `notes/style-guide-long.md` exists, don't edit long videos. When I add references to `reference/long/`, study them the way the shorts were studied and write that guide first. Don't apply the shorts guide to long videos.

1. Read `lessons/lessons.md`, then `notes/settings.md`, then the style guide for the format. Check the raw file's resolution and bitrate (settings, section 1). Where they disagree, the lesson wins. The copyright rules in section 1 of the shorts guide apply to every format and nothing overrides them except me.
2. Never change, move or delete the raw file. Work on copies.
3. Clean the voice with `python3 tools/clean_voice.py <raw> <out.wav>`, then transcribe with Whisper. Keep the best take of each line; cut pauses, false starts and filler words.
4. Plan the edit scene by scene in `plan.md`: what is said, layout, card, caption, sound. List the lessons that apply. Check `assets/library/` for something to reuse, but don't let videos start to look the same.
5. For Hinglish: Roman Hinglish captions for the hook, then short English. **Show me the English caption lines and wait for my OK before the final render.** Save them in `captions.md` marked `WAITING FOR OK`; change that to `APPROVED` when I agree. The daily 5 pm task (`daily-video-edit`) uses the same file, so don't restart a video that is waiting.
6. Build the cards and motion from scratch (HyperFrames by default). Aim for a polished, engaging edit: a moving hook, a visual for every point, and the pacing in the style guide.
7. Look at frames from every scene before calling it done: captions clear of the face, no typos, no overlaps, sound in sync. Fix, then run the style guide's checklist and check every lesson that applies.
8. Save the video as `<video-name>.mp4` in its finished folder, and list where every item came from in `sources.md`. Then run `tools/send_finished.sh`, which copies it to Google Drive for me to download. Do the same for every new version.

## Learning from my feedback

When I ask for a change or react to an edit:

1. Fix it. Save the new version as `<video-name>-v2.mp4`, `-v3` and so on, and keep the older ones.
2. In the same turn, add it to `lessons/lessons.md`: what I said, and the rule to follow next time. Say in one line what you recorded.
3. If it is unclear whether I mean this video or every video, ask.
4. If a new lesson contradicts an old one, replace the old one.
5. When the same feedback comes up twice, or I say "always", move the rule into the style guide and tell me.
6. Record what I liked too, not only what I corrected.
7. Keep every setting, rule and lesson in an `.md` file in this project, never only in chat, a script or Claude's memory. Technical values go in `notes/settings.md`.

Only my feedback becomes a lesson. Your own ideas go under "To try" in that file until I agree.

## Reusable library

Save things worth using again and log each one in `assets/library/README.md` before using it. The rules for what is allowed are at the top of that file.

## Changing the style

Use another style only when I ask for one, for that video only. The `lemo-opuscar` plugin has a library of named styles (its list: `~/.claude/plugins/marketplaces/lemolab/styles/README.md`). Our copyright rules still apply: bring in no third-party music, footage or voices.

## GitHub

The repo is **public**. Never commit footage, finished videos, voice recordings, frames showing my face, reference videos, other people's skills, my email or private details. `.gitignore` blocks most of these: don't force-add past it. **Before every commit and every push,** read the changes (`git diff --cached`), list the files that will become public, and look for secrets, credentials and personal details. `tools/check_private.sh` also runs by itself each time. If it blocks something, fix the cause: never skip it with `--no-verify`. Commit with the GitHub no-reply email already set in this repo.
