#!/usr/bin/env python3
"""Cross-platform installer for my-agent-skills (Windows / macOS / Linux)."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Install skills into Antigravity, shared .agents, Codex, and/or Claude Code."
    )
    parser.add_argument(
        "--target",
        nargs="+",
        choices=["all", "antigravity", "agents", "codex", "claude"],
        default=["antigravity", "agents", "codex"],
        help="Destination tool(s) to sync skills into (default: antigravity agents codex).",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent
    skills_src = repo_root / "skills"
    home = Path.home()

    target_map = {
        "antigravity": home / ".gemini" / "config" / "skills",
        "agents": home / ".agents" / "skills",
        "codex": home / ".codex" / "skills",
        "claude": home / ".claude" / "skills",
    }

    selected = (
        ["antigravity", "agents", "codex", "claude"]
        if "all" in args.target
        else args.target
    )

    skill_dirs = sorted(p for p in skills_src.iterdir() if p.is_dir())
    for t in selected:
        dest_root = target_map[t]
        dest_root.mkdir(parents=True, exist_ok=True)
        for skill in skill_dirs:
            dest_skill = dest_root / skill.name
            if dest_skill.exists():
                shutil.rmtree(dest_skill)
            shutil.copytree(skill, dest_skill)
            print(f"[OK] Installed '{skill.name}' -> {dest_skill}")

    print("\nDone. Start a new session in Antigravity / Codex / Claude Code to load the updated skills.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
