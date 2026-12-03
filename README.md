# my-agent-skills

Personal cross-machine Agent Skills repository compatible with **Antigravity**, **OpenAI Codex**, **Claude Code**, and standard `.agents/skills` clients.

## Included Skills

| Skill | Purpose |
|---|---|
| `geotech-paper-writing` | Geotechnical & engineering journal manuscript writing, revision, translation, full Chinese writing-style guide (`references/writing-style-zh.md`), strict three-line portrait LaTeX tables, verified author-year references (0 dead citations), and pre-submission QA (`scripts/audit_manuscript.py`). |

## Setup on Another Computer

### Quickest Cross-Platform Method (Windows / macOS / Linux)

```bash
git clone https://github.com/shijie774302906/my-agent-skills.git
cd my-agent-skills

# Install to Antigravity (~/.gemini/config/skills), shared (~/.agents/skills), and Codex (~/.codex/skills)
python install.py

# Or install to all supported tools (including Claude Code ~/.claude/skills)
python install.py --target all
```

### Alternative Shell Installers

- **Windows PowerShell**: `powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target all`
- **macOS / Linux**: `chmod +x install.sh && ./install.sh all`

### Updating Later

```bash
cd my-agent-skills
git pull
python install.py --target all
```

## Standalone Audit Script Usage

```bash
python skills/geotech-paper-writing/scripts/audit_manuscript.py path/to/main.tex
```
