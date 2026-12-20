#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET="$ROOT"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --target) TARGET="$(cd "$2" && pwd)"; shift 2 ;;
    -h|--help) echo "Usage: ./setup.sh [--target PROJECT_DIR]"; exit 0 ;;
    *) echo "Unknown option: $1" >&2; exit 2 ;;
  esac
done
mkdir -p "$TARGET/.agents/skills" "$TARGET/.claude/skills"
link_or_copy() {
  local src="$1" dst="$2" expected
  if [[ "$TARGET" == "$ROOT" ]]; then expected="../../skills/proof-cv"; else expected="$src"; fi
  if [[ -L "$dst" ]]; then
    if [[ "$TARGET" == "$ROOT" && "$(readlink "$dst")" == "$expected" ]]; then
      echo "Already installed: $dst"
      return
    fi
    echo "Refusing to replace an existing symlink: $dst" >&2
    exit 3
  elif [[ -e "$dst" ]]; then
    if [[ -d "$dst" ]] && diff -qr "$src" "$dst" >/dev/null 2>&1; then
      echo "Already installed: $dst"
      return
    fi
    echo "Refusing to overwrite existing directory: $dst" >&2
    echo "Move it aside manually, then rerun setup.sh." >&2
    exit 3
  fi
  if [[ "$TARGET" == "$ROOT" ]]; then
    if ln -s "$expected" "$dst" 2>/dev/null; then :; else cp -R "$src" "$dst"; fi
  else
    cp -R "$src" "$dst"
  fi
}
link_or_copy "$ROOT/skills/proof-cv" "$TARGET/.agents/skills/proof-cv"
link_or_copy "$ROOT/skills/proof-cv" "$TARGET/.claude/skills/proof-cv"
for f in AGENTS.md GEMINI.md; do if [[ ! -e "$TARGET/$f" && "$TARGET" != "$ROOT" ]]; then cp "$ROOT/$f" "$TARGET/$f"; fi; done
echo "Installed Proof CV skill into: $TARGET"
echo "Skill paths: .agents/skills/proof-cv and .claude/skills/proof-cv"
