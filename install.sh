#!/usr/bin/env bash
set -euo pipefail

THEME_NAME="Neon Forge"
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

usage() {
  printf 'Usage: %s /absolute/path/to/vault\n' "$0"
}

if [[ $# -ne 1 ]]; then
  usage
  exit 2
fi

VAULT_PATH="${1%/}"
if [[ ! -d "$VAULT_PATH" ]]; then
  printf 'Error: vault directory does not exist: %s\n' "$VAULT_PATH" >&2
  exit 1
fi

TARGET_DIR="$VAULT_PATH/.obsidian/themes/$THEME_NAME"
mkdir -p "$TARGET_DIR"

cp "$SCRIPT_DIR/theme.css" "$TARGET_DIR/theme.css"
cp "$SCRIPT_DIR/manifest.json" "$TARGET_DIR/manifest.json"
[[ -f "$SCRIPT_DIR/versions.json" ]] && cp "$SCRIPT_DIR/versions.json" "$TARGET_DIR/versions.json"

printf 'Neon Forge installed at:\n%s\n\n' "$TARGET_DIR"
printf 'In Obsidian, open Settings > Appearance and select Neon Forge.\n'
