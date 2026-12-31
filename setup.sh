#!/usr/bin/env bash
# Installs everything this workspace needs. Safe to run again: it skips what is already there.
#   ./setup.sh          install, then test
#   ./setup.sh --check  only test, install nothing
set -euo pipefail
cd "$(dirname "$0")"

EARSHOT_COMMIT=613c86743cc912c1dbbbf7a8c54ac472184b5b05
DF_VERSION=0.5.6
DF=tools/bin/deep-filter
have() { command -v "$1" >/dev/null 2>&1; }
say() { printf '\n== %s\n' "$1"; }

install_all() {
  say "Programs (ffmpeg, Whisper, Node, uv, yt-dlp, gitleaks)"
  local missing=() pair
  for pair in ffmpeg:ffmpeg whisper:openai-whisper node:node uv:uv yt-dlp:yt-dlp gitleaks:gitleaks; do
    have "${pair%%:*}" || missing+=("${pair##*:}")
  done
  if ((${#missing[@]})); then
    have brew || { echo "Missing: ${missing[*]}. Install Homebrew from https://brew.sh (Mac or Linux), then run this again."; exit 1; }
    brew install "${missing[@]}"
  else echo "already installed"; fi

  git config core.hooksPath tools/hooks   # private-details check before every commit and push

  say "Noise remover (DeepFilterNet $DF_VERSION)"
  if [[ -x $DF ]]; then echo "already installed"; else
    local target sum got
    case "$(uname -s)-$(uname -m)" in
      Darwin-arm64)  target=aarch64-apple-darwin;       sum=4601e7f4e4c03e59a4c5b5000216ef3add3e808799cfccd95e14e83ea4611081 ;;
      Darwin-x86_64) target=x86_64-apple-darwin;        sum=d3be84003acb7c23e738ad7f70a158ec779a8d233a82e7fa3e717d112eb5b50f ;;
      Linux-x86_64)  target=x86_64-unknown-linux-musl;  sum=70775e251eee44c0f2451a1e833326cf8bcbbe304d3e7cd12851e6fce72ef7da ;;
      Linux-aarch64) target=aarch64-unknown-linux-gnu;  sum=14e02a1c0028f3ca0bdf83b62b3336e56ba0556894ef295a95e8573f06557166 ;;
      *) echo "No build for this computer. On Windows, run this inside WSL."; exit 1 ;;
    esac
    mkdir -p tools/bin
    curl -fL --progress-bar -o "$DF.part" "https://github.com/Rikorose/DeepFilterNet/releases/download/v$DF_VERSION/deep-filter-$DF_VERSION-$target"
    got=$( (shasum -a 256 "$DF.part" 2>/dev/null || sha256sum "$DF.part") | cut -d' ' -f1)
    [[ $got == "$sum" ]] || { rm -f "$DF.part"; echo "The download does not match its checksum, so it was not installed."; exit 1; }
    chmod +x "$DF.part"; mv "$DF.part" "$DF"
  fi

  say "Sound effects (earshot)"
  if [[ -x tools/sound-env/bin/earshot ]]; then echo "already installed"; else
    uv venv -q --clear --python 3.12 tools/sound-env
    uv pip install -q --python tools/sound-env/bin/python "earshot @ git+https://github.com/Leonxlnx/earshot@$EARSHOT_COMMIT"
  fi

  say "Claude plugins and skills"
  if have claude; then
    local list item name source
    list=$(claude plugin list 2>/dev/null || true)
    for item in hyperframes@hyperframes=heygen-com/hyperframes lemo-opuscar@lemolab=lemomo-ai/lemo-opuscar ponytail@ponytail=DietrichGebert/ponytail; do
      name=${item%%=*}; source=${item##*=}
      if grep -qF "$name" <<<"$list"; then echo "$name already installed"; else
        claude plugin marketplace add "$source"; claude plugin install "$name"
      fi
    done
  else echo "Claude Code is not installed. Get it from https://claude.com/claude-code, then run this again."; fi
  if [[ -d $HOME/.claude/skills/remotion-create ]]; then echo "remotion skills already installed"; else
    npx --yes skills add remotion-dev/skills --global --agent claude-code --yes
  fi
  if [[ -d $HOME/.claude/skills/ffmpeg-skill ]]; then echo "ffmpeg-skill already installed"; else
    npx --yes ffmpeg-skill@5.6.11 setup --claude --no-ffmpeg
  fi
}

check_all() {
  say "Test"
  local bad=0 c
  for c in ffmpeg whisper node uv yt-dlp gitleaks; do have "$c" && echo "ok    $c" || { echo "MISSING $c"; bad=1; }; done
  t=$(mktemp -d); trap 'rm -rf "${t:-}"' EXIT
  ffmpeg -v error -f lavfi -i "sine=440:d=2,volume=0.3" -f lavfi -i "anoisesrc=d=2:a=0.01" -filter_complex amix "$t/in.wav"
  if python3 tools/clean_voice.py "$t/in.wav" "$t/out.wav" >/dev/null; then echo "ok    voice cleaning"; else echo "FAILED voice cleaning"; bad=1; fi
  if tools/sound-env/bin/earshot make --sound pop/soft --mono -o "$t/pop.wav" >/dev/null 2>&1 && [[ -s $t/pop.wav ]]; then echo "ok    sound effects"; else echo "FAILED sound effects"; bad=1; fi
  if npx --yes hyperframes --version >/dev/null 2>&1; then echo "ok    HyperFrames"; else echo "FAILED HyperFrames"; bad=1; fi
  if ((bad)); then echo; echo "Something above needs fixing."; exit 1; fi
  echo; echo "Ready. Open this folder in Claude Code. For the daily 5 pm check, see README.md."
}

[[ ${1:-} == --check ]] || install_all
check_all
