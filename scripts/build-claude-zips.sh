#!/usr/bin/env bash
# Usage: bash scripts/build-claude-zips.sh
# Builds one ZIP per skill in dist/ for upload to Claude.ai (Customize > Skills).
# Claude.ai expects the skill folder at the top level of the ZIP: <nama-skill>/SKILL.md.
set -euo pipefail
cd "$(dirname "$0")/.."

command -v zip >/dev/null 2>&1 || { echo "Error: perintah 'zip' tidak ditemukan. Pasang paket zip terlebih dahulu." >&2; exit 1; }

node scripts/validate-skills.mjs

CATEGORIES=$(node -e "console.log(JSON.parse(require('fs').readFileSync('.claude-plugin/plugin.json','utf8')).skills.map(s => s.replace(/^\.\//, '')).join(' '))")

rm -rf dist && mkdir -p dist
find $CATEGORIES -name SKILL.md | sort | while IFS= read -r skill_md; do
  dir="$(dirname "$skill_md")"
  name="$(basename "$dir")"
  (cd "$(dirname "$dir")" && zip -qr "$OLDPWD/dist/$name.zip" "$name" -x "*.DS_Store")
  echo "dist/$name.zip"
done
