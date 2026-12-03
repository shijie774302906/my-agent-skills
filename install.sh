#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_SRC="${REPO_ROOT}/skills"
TARGETS=("$@")

if [ ${#TARGETS[@]} -eq 0 ]; then
  TARGETS=("antigravity" "agents" "codex")
fi

install_to() {
  local dest_root="$1"
  mkdir -p "$dest_root"
  for skill_dir in "${SKILLS_SRC}"/*/; do
    [ -d "$skill_dir" ] || continue
    local skill_name
    skill_name="$(basename "$skill_dir")"
    rm -rf "${dest_root:?}/${skill_name}"
    cp -R "$skill_dir" "${dest_root}/${skill_name}"
    echo "[OK] Installed '${skill_name}' -> ${dest_root}/${skill_name}"
  done
}

for t in "${TARGETS[@]}"; do
  case "$t" in
    all)
      install_to "${HOME}/.gemini/config/skills"
      install_to "${HOME}/.agents/skills"
      install_to "${HOME}/.codex/skills"
      install_to "${HOME}/.claude/skills"
      ;;
    antigravity) install_to "${HOME}/.gemini/config/skills" ;;
    agents)      install_to "${HOME}/.agents/skills" ;;
    codex)       install_to "${HOME}/.codex/skills" ;;
    claude)      install_to "${HOME}/.claude/skills" ;;
    *)
      echo "Unknown target: $t (use: all | antigravity | agents | codex | claude)" >&2
      exit 1
      ;;
  esac
done

echo ""
echo "Done. Start a new session to load the updated skills."
