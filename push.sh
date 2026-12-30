#!/usr/bin/env bash
# Puts this folder on GitHub. Usage: ./push.sh https://github.com/you/your-empty-repo.git
set -e; cd "$(dirname "$0")"
URL="$1"; [ -z "$URL" ] && read -rp "Paste the address of your empty GitHub repo: " URL
[ -d .git ] || git init -q -b main
git config user.name >/dev/null || git config user.name "In This Town"; git config user.email >/dev/null || git config user.email "you@example.com"
git add -A; git commit -qm "In This Town" || true
git remote remove origin 2>/dev/null || true; git remote add origin "$URL"; git push -u origin HEAD:main; echo "Done: $URL"
