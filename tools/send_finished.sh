#!/usr/bin/env bash
# Copies finished videos to Google Drive ("My Drive/Raw Videos/finished/short" and "/long") for download.
# Each file is sent once: .sent-to-drive lists them, so one deleted from Drive later does not come back.
# Never deletes or replaces anything.     OUT=<folder> RENDERS=<folder> SENT=<file> are for testing
set -uo pipefail
shopt -s nullglob
cd "$(dirname "$0")/.."
RENDERS=${RENDERS:-assets/renders}; SENT=${SENT:-.sent-to-drive}

if [[ -z ${OUT:-} ]]; then
  drives=("$HOME"/Library/CloudStorage/GoogleDrive-*/"My Drive/Raw Videos")
  ((${#drives[@]})) || { echo "Google Drive's 'Raw Videos' folder was not found. Is Google Drive open and signed in?"; exit 1; }
  OUT="${drives[0]}/finished"
fi
touch "$SENT"; new=0; bad=0
for kind in short long; do
  for src in "$RENDERS/$kind"/*/*.mp4; do
    id=${src#"$RENDERS"/}; dst="$OUT/$kind/$(basename "$src")"
    grep -qxF -- "$id" "$SENT" && continue
    ffprobe -v error "$src" 2>/dev/null || { echo "NOT READY $id: still rendering or damaged."; bad=1; continue; }
    mkdir -p "$OUT/$kind"
    if [[ -e $dst ]] && ! cmp -s "$src" "$dst"; then echo "SKIPPED $id: a different file with this name is in Drive."; bad=1; continue; fi
    if [[ -e $dst ]] || { cp "$src" "$dst.part" && cmp -s "$src" "$dst.part" && mv -n "$dst.part" "$dst"; }; then
      echo "$id" >>"$SENT"; echo "SENT $id"; new=$((new + 1))
    else
      rm -f "$dst.part"; echo "FAILED $id: could not copy. Is Drive full?"; bad=1
    fi
  done
done
echo "$new video(s) sent."
exit $bad
