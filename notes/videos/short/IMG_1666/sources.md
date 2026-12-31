# IMG_1666: where everything came from

| Item | Origin | Allowed because |
|---|---|---|
| Picture and voice | `raw-videos/short/IMG_1666.mp4` | Recorded by the user |
| Calendar, chart, 100-day grid, week, list, notes window, icons | Drawn in code for this video (`project/build.py`) | Made from scratch |
| Inter, Playfair Display Italic | `fonts/` | SIL Open Font License |
| whoosh_soft, whoosh_fast, pop_1, pop_3_low, ding_1 | `sfx/` | Synthesized for this workspace |
| Music, b-roll, logos, screenshots | None used | |

To rebuild: in `project/`, run `python3 cut.py <raw file> assets/base.mp4`, `python3 build.py`, then `npx hyperframes render --quality high`.

## v2 changes
- Voice cleaned with `tools/clean_voice.py` (DeepFilterNet). No voice was generated or altered in wording.
- Effects replaced by 13 sounds made with earshot (`sfx/earshot/`). Still no music or b-roll.
- Speaker cutout in the hook made on this computer from the user's own footage (`hyperframes remove-background`), edges trimmed with `project/matte.py`.
- On-screen question "Can I post every day for 100 days?" was written by Claude, not spoken.
- v2 rebuild: `clean_voice.py`, then `cut.py <raw> assets/voice.wav assets/base-v2.mp4`, `build.py`, render. v1 scripts are kept as `cut-v1.py` and `build-v1.py`.

## v3 changes
- Same content as v2. Lighter noise filter, more sharpening, higher export quality; hook cutout remade from the sharper footage. v2 scripts are kept as `cut-v2.py` and `build-v2.py`.
- v3 rebuild: `python3 cut.py ../../../../../raw-videos/short/IMG_1666.mp4 assets/voice.wav assets/base-v3.mp4`, `python3 build.py`, then `npx hyperframes render --crf 12`.
