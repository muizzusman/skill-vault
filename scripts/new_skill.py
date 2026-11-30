"""Start a new skill from the template. Usage: python scripts/new_skill.py my-skill-name"""
import datetime, re, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
name = sys.argv[1] if len(sys.argv) > 1 else sys.exit("give a kebab-case name, e.g. python scripts/new_skill.py vibe-check")
if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name): sys.exit("name must be kebab-case: lowercase, numbers, hyphens")
folder = BASE / "skills" / name
if folder.exists(): sys.exit(f"skills/{name} already exists")
folder.mkdir(parents=True)
tpl = (BASE / "templates" / "SKILL.template.md").read_text(encoding="utf8")
(folder / "SKILL.md").write_text(tpl.replace("{{name}}", name), encoding="utf8")
(folder / "CHANGELOG.md").write_text(f"# Changelog\n\n## 1.0.0 ({datetime.date.today()})\n- First version.\n", encoding="utf8")
print(f"created skills/{name}/ (SKILL.md + CHANGELOG.md). Now fill in SKILL.md and add a row to README.md.")
