#!/usr/bin/env bash
# Removes Funder: only the skill folders our installer marked as ours. Nothing you made with it is ever touched.
set -euo pipefail
MARKER=".funder-install"
COMMANDS="today scout investors plan deck closer market model coach terms dataroom updates"   # written by scripts/sync.py from skill.json
removed=0
for base in funder bmac-funder; do
  for name in "$base" $(for s in $COMMANDS; do printf '%s-%s ' "$base" "$s"; done); do
    dir="$HOME/.claude/skills/$name"
    [ -e "$dir" ] || continue
    if [ -f "$dir/$MARKER" ]; then
      rm -rf "$dir"; removed=$((removed + 1))
    else
      printf 'Left %s alone: Funder did not install it.\n' "$dir"
    fi
  done
done
if [ "$removed" -gt 0 ]; then printf 'Removed Funder (%s skill folders).\n' "$removed"; else printf 'Funder was not installed.\n'; fi
