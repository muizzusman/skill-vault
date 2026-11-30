# skill-vault

My personal collection of [Claude](https://claude.ai) skills. Each skill is a folder with a `SKILL.md` that teaches Claude to do one job really well, every time.

Built and maintained by [Muizz](https://github.com/muizzusman).

## Skills

| Skill | What it does | Command | Version |
|---|---|---|---|
| [let-me-cook](skills/let-me-cook) | Drop in an unsolved assignment questionnaire and get back a solved, ready-to-upload Word file in a clean plain academic format, written like a real student. | `/let-me-cook` | 1.1.0 |
| [mid-cooker](skills/mid-cooker) | Attach a course's lecture slides and get 2-3 non-overlapping 25-mark practice mids as PDFs, each with an answer key, marking scheme and coverage map, built only from the slides. | `/mid-cooker` | 1.0.0 |

## Install a skill

1. Grab the zip: open the latest [release](../../releases) and download `<skill-name>.zip`, or run `python scripts/package.py <skill-name>` and take it from `dist/`.
2. In Claude, open your skills settings and upload the zip.
3. Use it by typing `/<skill-name>` in a chat, or just ask for the task.

Upload the zip as it is. Don't unzip it first.

## Repo layout

```
skills/<name>/SKILL.md       the skill itself (this is what Claude reads)
skills/<name>/CHANGELOG.md   what changed in each version (not uploaded)
scripts/new_skill.py         start a new skill from the template
scripts/validate.py          check every skill's name and description
scripts/package.py           zip skills into dist/ for upload
templates/                   starter SKILL.md
```

## Workflow

New skill:
```
python scripts/new_skill.py my-new-skill
```
Fill in `skills/my-new-skill/SKILL.md`, then add a row to the table above.

Improving a skill:
1. Edit its `SKILL.md`.
2. Add an entry at the top of its `CHANGELOG.md` and bump the version in the table above (1.0.0 to 1.1.0 for new features, 1.0.1 for small fixes).
3. Run `python scripts/validate.py`.
4. Commit and push. GitHub checks every skill on each push.
5. Re-upload the new zip to Claude so your account uses the latest version.

Releasing a bundle of zips:
```
git tag v2026.12.01
git push --tags
```
GitHub Actions validates and zips every skill, then attaches the zips to a new release.

## License

[MIT](LICENSE)
