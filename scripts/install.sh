#!/usr/bin/env bash
# Install Director Mode skills into ~/.claude/skills (or $1), then offer to connect the Kenerate MCP.
# Runs only local copies from this repository. Nothing is downloaded.
set -euo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"
DEST="${1:-$HOME/.claude/skills}"
mkdir -p "$DEST"
for dir in "$HERE"/skills/*/; do
  name="$(basename "$dir")"
  if [ -e "$DEST/$name" ]; then
    echo "skip   $name (already in $DEST; remove it first to update)"
  else
    cp -R "$dir" "$DEST/$name"
    echo "added  $name"
  fi
done
echo
echo "Skills installed in $DEST"
if command -v claude >/dev/null 2>&1; then
  read -r -p "Connect the Kenerate MCP to Claude Code now (browser sign-in)? [Y/n] " ok
  if [ -z "$ok" ] || [ "$ok" = "y" ] || [ "$ok" = "Y" ]; then
    claude mcp add --transport http --scope user kenerate https://mcp.kenerateai.com/mcp || true
    echo "Now open Claude Code, type /mcp, pick 'kenerate' and choose Authenticate."
  fi
else
  echo "Next: connect Kenerate. In Claude Code run:"
  echo "  claude mcp add --transport http --scope user kenerate https://mcp.kenerateai.com/mcp"
  echo "Other clients: https://kenerateai.com/app/mcp  (or ask Claude: \"connect Kenerate\")"
fi
