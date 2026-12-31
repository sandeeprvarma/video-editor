# AI Video Editing Workspace

My workspace for editing shorts and long-form videos with Claude. Claude follows my style guides, learns from my feedback, and saves finished videos here.

## Folders

| Folder | What goes in it |
|---|---|
| `raw-videos/short/`, `raw-videos/long/` | New footage to edit. Claude never changes these files. |
| `reference/short/`, `reference/long/` | Videos whose editing style I like. For studying only; nothing from them is used in my videos. |
| `assets/renders/short/`, `assets/renders/long/` | Finished videos, one folder each. Revisions are saved as `-v2`, `-v3`. |
| `assets/library/` | Reusable graphics, templates, images and b-roll that are free of copyright limits. Its README logs every item and its license. |
| `fonts/`, `sfx/`, `music/` | Free fonts, sound effects and music. `music/` is empty for now. |
| `notes/` | Style guides, `settings.md` (every voice, picture, sound and export setting), plus the plan, captions and sources for each video in `notes/videos/`. |
| `lessons/` | What Claude has learned from my feedback. |

## Workflow

1. Put a video in `raw-videos/short/` or `raw-videos/long/`, or upload it from anywhere to `Raw Videos/short` or `Raw Videos/long` in Google Drive. Then tell Claude, or wait for the daily 5 pm check.
2. For Hinglish videos, approve the English caption lines.
3. Download the finished video from `Raw Videos/finished` in Google Drive, watch it and say what to change. Claude fixes it and records the lesson.

## Set up on another computer

You need a Mac or Linux computer ([WSL](https://learn.microsoft.com/windows/wsl/install) on Windows), [Homebrew](https://brew.sh) and [Claude Code](https://claude.com/claude-code).

1. Get the project:

   ```bash
   gh repo clone video-editor
   ```

2. Install the tools and test them:

   ```bash
   cd video-editor && ./setup.sh
   ```

3. Open the folder in Claude Code and say: "Create the daily 5 pm task from `setup/daily-video-edit.md`, using this folder's path." Turn it on for one computer only, or both will edit the same video.

**This repo is public, so these are not in it.** Copy the ones you need to the new computer yourself (AirDrop, cable or a private cloud drive):

- Raw footage, finished videos and voice recordings: `raw-videos/`, `assets/renders/`, and the footage, cutout and voice files in `notes/videos/*/*/project/assets/`.
- Reference videos: `reference/`. They are other creators' work.
- Extra skills made by other people: `.claude/skills/`. The editing workflow does not need them.

**Privacy check:** `tools/check_private.sh` runs before every commit and push, and blocks secrets, personal details and footage. Put extra private words (phone number, full name) in a file called `.private-words`, one per line; it stays on your computer. On a new computer, first set the GitHub no-reply email with `git config user.email`.

**Keeping computers in sync:** ask Claude to commit and push after a video or new lesson, and to pull before starting on the other computer.
