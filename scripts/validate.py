"""Check every skill in skills/ before committing. Usage: python scripts/validate.py"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "skills"
errors = []
for folder in sorted(p for p in ROOT.iterdir() if p.is_dir()):
    md = folder / "SKILL.md"
    if not md.exists():
        errors.append(f"{folder.name}: missing SKILL.md"); continue
    text = md.read_text(encoding="utf8")
    fm = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not fm:
        errors.append(f"{folder.name}: missing --- frontmatter ---"); continue
    meta = dict(re.findall(r"^(\w+):\s*(.+)$", fm.group(1), re.M))
    name, desc = meta.get("name", ""), meta.get("description", "")
    if name != folder.name: errors.append(f"{folder.name}: name '{name}' must match folder name")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(f"{folder.name}: name must be kebab-case, max 64 chars")
    if re.search(r"claude|anthropic", name): errors.append(f"{folder.name}: name can't contain 'claude' or 'anthropic'")
    if not desc: errors.append(f"{folder.name}: missing description")
    if len(desc) > 1024: errors.append(f"{folder.name}: description over 1024 chars")
    if "<" in desc or ">" in desc: errors.append(f"{folder.name}: no angle brackets in description")
    if not (folder / "CHANGELOG.md").exists(): errors.append(f"{folder.name}: add a CHANGELOG.md")
    print(f"checked {folder.name}")
print("ALL GOOD" if not errors else "PROBLEMS:\n- " + "\n- ".join(errors))
sys.exit(1 if errors else 0)
