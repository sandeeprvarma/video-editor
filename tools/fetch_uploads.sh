#!/usr/bin/env bash
# Copies new videos from Google Drive ("My Drive/Raw Videos/short" and "/long") into raw-videos/.
# Never changes or deletes anything in Drive, and never replaces a raw video.
#   tools/fetch_uploads.sh            UPLOADS=<folder> uses another source folder
set -uo pipefail
shopt -s nullglob nocaseglob
cd "$(dirname "$0")/.."
RAW=${RAW:-raw-videos}

if [[ -z ${UPLOADS:-} ]]; then
  drives=("$HOME"/Library/CloudStorage/GoogleDrive-*/"My Drive/Raw Videos")
  ((${#drives[@]})) || { echo "Google Drive's 'Raw Videos' folder was not found. Is Google Drive open and signed in?"; exit 1; }
  UPLOADS=${drives[0]}
fi
[[ -d $UPLOADS ]] || { echo "Upload folder not found."; exit 1; }

new=0; bad=0
size() { wc -c <"$1" | tr -d ' '; }
for kind in short long; do
  mkdir -p "$RAW/$kind"
  for src in "$UPLOADS/$kind"/*.{mp4,mov,m4v}; do
    name=$(basename "$src"); dst="$RAW/$kind/$name"
    want=$(stat -f %z "$src" 2>/dev/null || stat -c %s "$src")
    if [[ -e $dst ]]; then
      [[ $(size "$dst") == "$want" ]] || { echo "SKIPPED $kind/$name: a different video with this name is already here. Rename it in Drive."; bad=1; }
      continue
    fi
    # reading the file makes Drive download it; it gets its real name only once complete
    if cp "$src" "$dst.part" && [[ $(size "$dst.part") == "$want" ]] && ffprobe -v error -select_streams v -show_entries stream=codec_type -of csv=p=0 "$dst.part" 2>/dev/null | grep -q video; then
      mv -n "$dst.part" "$dst"; echo "ADDED $kind/$name"; new=$((new + 1))
    else
      rm -f "$dst.part"; echo "NOT READY $kind/$name: it has not finished uploading or is not a working video. Will try again next time."; bad=1
    fi
  done
done
echo "$new new video(s)."
exit $bad
