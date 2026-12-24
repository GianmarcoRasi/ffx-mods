"""Write README.md from registry.json and the catalogue. Edit the text here, not in README.md."""
import collections, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TITLES = {"loaders": "Loaders and mod managers", "mods": "Mods", "randomizers": "Randomizers", "translations": "Translations",
          "trainers": "Trainers and minigame helpers", "tools": "Modding tools, editors and guides"}


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def folder(p):
    """Where a project lives: mods are submodules here, remakes sit in ffx-remakes next to this repository."""
    return ROOT / "mods" / p["name"] if p["collection"] == "mods" else ROOT.parent / "ffx-remakes" / p["name"]


def cell(s):
    return " ".join((s or "").replace("|", "/").replace("<", "&lt;").split())


def write():
    projects = load("registry.json")["projects"]
    rel = load("catalogue/releases.json")
    mods = [p for p in projects if p["collection"] == "mods"]
    remakes = [p for p in projects if p["collection"] == "remakes"]
    count = collections.Counter(r["project"] for r in rel)
    tag = {r["project"]: r["tag"] for r in rel}
    s = f"""# FFX mods

A collection of mods and modding tools for the Final Fantasy X/X-2 HD Remaster, started on 2026-12-24.

- **{len(mods)} projects** from GitHub and GitLab in `mods/`, each a git submodule pinned to the version collected. They belong to their authors, under their own licences.
- **A list of {len(rel)} release files**, the newest release of each project that has one. They aren't kept here: `scripts/fetch_releases.py` downloads a project's into `releases/`, which git ignores.
- **[{len(load("catalogue/nexus.json"))} Nexus Mods entries](catalogue/nexus.md)**, as a catalogue with links. The files themselves need a Nexus account.
- **{len(remakes)} fan remakes and engine ports**, listed at the end. Each is a repository of its own in `ffx-remakes`, next to this one.

## Names and updates

Every folder is named `author-name`, in lowercase with hyphens. [registry.json](registry.json) links each of those names to the official one, its address and its category (loader, mod, tool and so on).

```
python scripts/update.py                  # what has a newer version
python scripts/update.py --apply          # fetch the new versions
python scripts/fetch_releases.py NAME     # download a project's release files, or --all
```

`--apply` changes the folders but doesn't commit, so `git status` then shows which projects moved. To add a project, add it to `registry.json`, run `update.py --apply` with its name, then `git submodule add <url> mods/<name>` if it's a mod.

## Before installing anything

- Windows Defender found no threats in the projects, remakes or release files on 2026-12-24. That lowers the risk but doesn't prove they are safe, and it doesn't cover later updates. Nothing here has been run or tested, and almost none of the programs are signed by their authors.
- The mods can't all be installed together, so choose one loader first. Fahrenheit's [compatibility guide](mods/fahrenheit-crew-fahrenheit/docs/guides/guide-compat.md) covers Untitled Project X (UnX) and ffgriever's External File Loader, whose mods can usually be converted to Fahrenheit's format.
- "None" under Licence means GitHub recognises no licence. Ask the author before passing those files on.

## Getting everything on another PC

```
git -c core.longpaths=true submodule update --init --depth 1 --jobs 8
python scripts/update.py --apply
```

The second command also clones the remakes, and moves every project to its newest version.
"""
    for c, title in TITLES.items():
        s += f"\n## {title}\n\n| Folder | Official name | Licence | Release | Description |\n|---|---|---|---|---|\n"
        for p in (p for p in mods if p["category"] == c):
            n = count[p["name"]]
            s += (f'| [{p["name"]}](mods/{p["name"]}) | [{p["official"]}]({p["url"][:-4]}) | {p["licence"]} | '
                  f'{cell(tag[p["name"]]) + f" ({n})" if n else ""} | {cell(p["description"])} |\n')
    s += "\n## Fan remakes and engine ports\n\n| Folder in `ffx-remakes` | Official name | Licence | Description |\n|---|---|---|---|\n"
    for p in remakes:
        s += f'| {p["name"]} | [{p["official"]}]({p["url"][:-4]}) | {p["licence"]} | {cell(p["description"])} |\n'
    (ROOT / "README.md").write_text(s, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    write()
