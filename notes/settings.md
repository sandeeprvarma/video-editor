# Settings

Every technical setting used in my videos, for shorts and long-form. The look is in the style guide, and what I said is in `lessons/lessons.md`. When a setting changes, change it here in the same turn.

"Approved" means I agreed to it. "In use" means Claude chose it and I haven't objected.

## 1. Check the raw file first

| Check | Rule |
|---|---|
| Resolution | Shorts should be at least 1080 x 1920. If smaller, tell me before editing that the original from the phone would be sharper, but don't stop the edit |
| Bitrate | Under about 5 Mbps at 1080p usually means a compressed copy (WhatsApp, email, export). Say so |
| Raw file | Never changed, moved or deleted |

Command: `ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,bit_rate -of default=nw=1 <raw>`

## 2. Voice (approved 2027-01-01, for every video)

`python3 tools/clean_voice.py <raw> <out.wav>` with its defaults. Don't change them without asking.

| Step | Setting |
|---|---|
| Noise removal | DeepFilterNet, strength 30 dB |
| Tone | Cut below 75 Hz; -2.5 dB at 260 Hz; +2.5 dB at 3400 Hz; +2.5 dB above 9 kHz; light de-esser 0.25 |
| Evening out | Compressor: threshold -30 dB, ratio 3, attack 6 ms, release 140 ms |
| Level | One fixed gain to about -14.5 LUFS, then a limiter. Never one-pass `loudnorm`: it turns up the noise in pauses |
| Target | At least 45 dB between voice and noise. If a recording can't reach it, tell me |

Finished mix: **-14 LUFS**, peaks below -1 dB. Cutting out pauses raises the loudness, so measure the finished video and lower the voice to match (IMG_1666 needed -2.6 dB, in `cut.py`).

## 3. Picture

| Step | Setting | Status |
|---|---|---|
| Clean up | `deblock=filter=weak:block=8,hqdn3d=1:0.8:3:3` | In use since v3 |
| Enlarge to 1080 x 1920 | Lanczos, only if the raw is smaller | In use |
| Sharpen | `cas=0.5,unsharp=7:7:0.6:3:3:0`. Stronger settings showed compression blocks on hair and beard | In use since v3 |
| Color for IMG_1666 (dim, yellow room) | `eq=gamma=1.22:contrast=1.06:saturation=1.02`, then `colorbalance=rm=0.02:gm=-0.035:bm=0.06:rh=0.01:gh=-0.03:bh=0.05` | Match to each video, don't copy |
| Zooms | Every zoom softens the face. With a raw below 1080p, stay under about 1.1x apart from a very short hook move | In use |

A sharp file needs a sharp source. No setting brings back detail the raw doesn't have.

## 4. Speech to text and captions

Use the installed Whisper with `large-v3-turbo`. Don't install ffmpeg-skill's speech model (my choice).

| Speech | Settings |
|---|---|
| English | `--language en` |
| Hindi | `--language hi`, with a prompt written in Hindi |
| Hinglish | `--language hi`, with a Roman Hinglish prompt that lists the English terms and product names. Never `en` without a prompt: it translates |

- Word times drift around long pauses: cut first, then transcribe the cut again.
- Proofread names: "Claude" often becomes "Cloud".
- Hinglish videos: Roman Hinglish for the hook, then short English. I approve the English lines first.
- Caption look and position: style guide, section 5.

## 5. Hook

- Open on the strongest spoken line, even if it was said later. Never change its meaning.
- Something moves in the first frame. A question or number stays on screen, readable without sound.
- IMG_1666 example: number behind the head (`hyperframes remove-background`, then edges trimmed with `matte.py`), wall darkened, zoom from 1.24x to 1.035x as the number lands at 0.66 s.

## 6. Sound effects

Make them with `tools/sound-env/bin/earshot make --sound <id> --mono -o <file.wav>`. Naming the sound in words can pick a different one, so always use `--sound`. earshot writes 24-bit files; convert to 16-bit before `build.py` reads them. Ready-made ones are in `sfx/earshot/`.

| Moment | Sound | Volume used |
|---|---|---|
| Hook number lands | `boom/deep` + `sub_drop/pro` | 0.62 + 0.34 |
| Number counting | `tick/switch` | 0.16 |
| Layout change | `whoosh/fast` or `whoosh/soft` | 0.24-0.30 |
| Tick or click | `click/mouse` | 0.20 |
| Calendar page | `page/turn` | 0.22-0.30 |
| List item | `pop/soft` | 0.30 |
| Bad point / good point | `hit/drop` / `success/fifth` | 0.34 / 0.20 |
| Typing | `keyboard/laptop` | 0.17 |
| Ending | `success/done` | 0.24 |

- The loudest point of the sound lands on the action.
- Keep effects about 12 dB or more under the voice; the hook hit may be closer.
- No music unless I ask.
- Openverse: CC0 only, 10 searches a day without an account.

## 7. Export

| Setting | Value |
|---|---|
| Size | 1080 x 1920, 30 fps, H.264, AAC 48 kHz |
| Quality | `npx hyperframes render --crf 12` (about 18 Mbps). Apps compress every upload again, so give them a high-quality file |
| Before that | `npx hyperframes check --json` must show 0 errors |
| Name | `<video-name>.mp4`, then `-v2`, `-v3`. Older versions stay |

## 8. Posting without losing quality

- Move the file by AirDrop, cable or a cloud drive. WhatsApp and similar apps shrink it.
- Instagram: turn on the "upload at highest quality" option in its media quality settings (menu names can change).
- YouTube: a new upload looks soft until the HD version finishes processing.

## 9. Google Drive: raw uploads and finished videos

- Google Drive folder `Raw Videos`, with `short` and `long` inside. `tools/fetch_uploads.sh` copies new videos to `raw-videos/` at the 5 pm check, or when I mention a new video.
- **Only the `Raw Videos` folder may be used.** Never open, list, search or copy anything else in Google Drive. Keep the Drive app on "Stream files", never "Mirror files", with no computer folders backed up.
- It never deletes from Drive and never replaces a raw video. Two different videos with the same name: rename one in Drive.
- Finished videos go to `Raw Videos/finished/short` or `/long` with `tools/send_finished.sh`, once each. `.sent-to-drive` (this computer only) lists what was sent, so files I delete later are not sent or edited again. Keep that file when cleaning up.
- I do the clean-up. Never delete raw or finished videos, here or in Drive, unless I ask.
- Upload the original: Photos > Share > Save to Files, or the Drive app. Never through WhatsApp.
- Tailscale is not used: its servers could not be reached (checked 2027-01-01).

## 10. Tools

| Tool | For | Where |
|---|---|---|
| HyperFrames | Cards, motion, render | `npx hyperframes` |
| ffmpeg | Cutting, color, measuring | Homebrew |
| Whisper | Speech to text | Homebrew |
| DeepFilterNet 0.5.6 | Noise removal | `tools/bin/deep-filter` |
| earshot | Sound effects | `tools/sound-env/` |
| Google Drive | Phone uploads | Mac app |
| gitleaks | Finds secrets before a commit or push | Homebrew, run by `tools/check_private.sh` |

Claude may install or build free tools that save time or tokens, keeps them in `tools/`, and tells me what was added.
