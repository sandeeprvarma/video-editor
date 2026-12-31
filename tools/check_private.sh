#!/usr/bin/env bash
# Stops secrets, personal details and footage from reaching the public repo.
# Runs by itself before every commit and push (tools/hooks). By hand: tools/check_private.sh
# Personal words come from this computer, plus one per line in .private-words (never committed).
set -uo pipefail
cd "$(git rev-parse --show-toplevel)"
bad=0
fail() { printf 'BLOCKED: %s\n' "$1"; bad=1; }

command -v gitleaks >/dev/null || { echo "BLOCKED: gitleaks is missing. Run ./setup.sh"; exit 1; }
gitleaks git --staged --no-banner --redact --log-level error . || fail "possible secret in the files being committed"
gitleaks git --no-banner --redact --log-level error . || fail "possible secret in the commit history"

words=$(mktemp); trap 'rm -f "$words"' EXIT
{ git config --global user.email; echo "$HOME"; id -F 2>/dev/null; cat .private-words 2>/dev/null; } | grep -E '.{4,}' >"$words"
# file names only, so the private word itself is not printed
hits=$(git grep --cached -liaF -f "$words" -- . || true)
[[ -z $hits ]] || fail "personal details in: $hits"
hits=$(git grep --cached -liIE '[A-Z0-9._%+-]+@(gmail|yahoo|outlook|hotmail|icloud|proton)[.a-z]+' -- . || true)
[[ -z $hits ]] || fail "email address in: $hits"

hits=$(git ls-files | grep -iE '\.(mp4|mov|m4v|webm|mkv|avi|m4a|mp3|heic|pem|key|p12)$|(^|/)\.env|/assets/[^/]*\.wav$|^notes/.*\.(jpe?g|png)$|^\.claude/skills/' || true)
[[ -z $hits ]] || fail "private or third-party files: $hits"

if git rev-parse -q --verify HEAD >/dev/null; then
  git log --all --format='%ae%n%ce' | grep -vE '@users\.noreply\.github\.com$|^noreply@' >/dev/null && fail "a commit shows a real email address"
fi
[[ $(git config user.email) == *@users.noreply.github.com ]] || fail "set the GitHub no-reply email: git config user.email <id>+<name>@users.noreply.github.com"

((bad)) && { echo "Nothing was sent. Fix the above and try again."; exit 1; }
echo "Private check passed."
