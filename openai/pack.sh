#!/bin/sh
# Builds the ZIP for OpenAI's plugin directory: the same skills with OpenAI's manifest.
#   sh openai/pack.sh teleprompter-here.zip
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
case "${1:?Say where to write the ZIP}" in /*) out=$1 ;; *) out=$PWD/$1 ;; esac
dir=$(mktemp -d)
trap 'rm -r "$dir"' EXIT
mkdir "$dir/assets"
cp "$root/openai/plugin.json" "$root/openai/mcp.json" "$root/teleprompter-here/README.md" "$root/teleprompter-here/LICENSE" "$dir"
cp "$root/teleprompter-here/.claude-plugin/icon.png" "$dir/assets/icon.png"
cp -R "$root/teleprompter-here/skills" "$dir/skills"
rm -f "$out"
cd "$dir" && zip -qrDX "$out" . -x '*.DS_Store'
