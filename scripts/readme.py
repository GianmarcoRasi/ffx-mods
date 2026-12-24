"""Write README.md from registry.json and the catalogue. Edit the text here, not in README.md."""
import collections, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TITLES = {"loaders": "Loaders and mod managers", "mods": "Mods", "randomizers": "Randomizers", "translations": "Translations",
          "trainers": "Trainers and minigame helpers", "tools": "Modding tools, editors and guides"}


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def folder(p):
    return ROOT / "submodules" / p["name"]


def cell(s):
    return " ".join((s or "").replace("|", "/").replace("<", "&lt;").split())


def write():
    from fetch_mods import installable

    mods = load("registry.json")["projects"]
    files = [r for r in load("catalogue/releases.json") if installable(r)]
    tag = {r["project"]: r["tag"] for r in files}
    contents = "\n".join(f"- [{t}](#{t.lower().replace(',', '').replace(' ', '-')}) ({sum(p['category'] == c for p in mods)})" for c, t in TITLES.items())
    s = f"""# FFX mods

Mods and modding tools for the **Final Fantasy X/X-2 HD Remaster** on PC, gathered in one place: {len(mods)} projects from GitHub and GitLab, and a catalogue of {len(load("catalogue/nexus.json"))} mods on Nexus Mods.

Everything here belongs to its authors. This repository links to their work and holds no copies of it.

{contents}
- [Nexus Mods catalogue](catalogue/nexus.md) (textures, outfits, difficulty, saves and more)

Looking for fan remakes, PC ports or decompilations instead? See [ffx-remakes](https://github.com/GianmarcoRasi/ffx-remakes).

## Installing a mod

You don't need to clone this repository. Find the mod below, open its **Download** link, and follow its author's instructions.

Most mods need a loader, and they can't all be installed together, so start by choosing one:

- **[Fahrenheit](https://github.com/fahrenheit-crew/fahrenheit)** is actively developed, and many of the newer mods below are made for it. It also loads replacement game files. Start with its [installation guide](https://github.com/fahrenheit-crew/fahrenheit/blob/HEAD/docs/guides/guide-install.md).
- **[External File Loader](https://www.nexusmods.com/finalfantasyxx2hdremaster/mods/150)** by ffgriever loads replacement files, and many Nexus mods are made for it. Fahrenheit replaces it when both are installed, and its [compatibility guide](https://github.com/fahrenheit-crew/fahrenheit/blob/HEAD/docs/guides/guide-compat.md) recommends converting those mods.
- **[Untitled Project X](https://github.com/Kaldaien/UnX)** (UnX) is older. Fahrenheit's authors believe it is no longer supported, but some texture mods still ask for it.

**Before you install anything,** back up your saves, and read the mod's own page. The mods haven't been tested for this list. A Windows Defender scan of the projects and most of their downloads found no threats on 2026-12-24, but that is no guarantee, and it doesn't cover later versions.
"""
    for c, title in TITLES.items():
        s += f"\n## {title}\n\n| Project | What it does | Download | Licence |\n|---|---|---|---|\n"
        for p in sorted((p for p in mods if p["category"] == c), key=lambda p: p["official"].split("/")[1].lower()):
            author, name = p["official"].split("/")
            page = p["url"][:-4]
            get = f'[{cell(tag[p["name"]])}]({page}/releases)' if p["name"] in tag else "On its page"
            s += f'| [{name}]({page}) by {author} | {cell(p["description"])} | {get} | {p["licence"]} |\n'
    s += """
"On its page" means the project publishes no ready-made download: look for instructions on its page, or build it from its source code. "None" under Licence means GitHub recognises no licence, so ask the author before you reuse or share the files.

## Getting the whole collection

You need [Git](https://git-scm.com/) and Python 3.9 or newer.

```
git clone https://github.com/GianmarcoRasi/ffx-mods.git
cd ffx-mods
git -c core.longpaths=true submodule update --init --depth 1 --jobs 8
python scripts/fetch_mods.py
```

The third command downloads every project's source code, about 2.5 GB. The last one downloads the files to install, about 3 GB. Add names to it, such as `fetch_mods.py kaldaien-unx`, to get only those.

| Folder or file | What it holds |
|---|---|
| `submodules/` | Each project's source code, as a git submodule pinned to one version |
| `mods/` | The files to install. It appears once you run `fetch_mods.py`, and isn't part of the repository |
| `catalogue/` | The Nexus Mods catalogue and the list of downloads |
| `registry.json` | Links each folder's name, `author-name`, to the project's official name and address |
| `scripts/` | Download, update and README scripts |

To see which projects have newer versions, run `python scripts/update.py`. Add `--apply` to fetch them, which also needs the [GitHub CLI](https://cli.github.com/), signed in.

## Suggesting a mod or a correction

Is a mod missing, or a description wrong? [Open an issue](https://github.com/GianmarcoRasi/ffx-mods/issues). If you're the author of something listed here and want it changed or taken off the list, open one too.

`README.md` is written by `scripts/readme.py`, so pull requests should change `registry.json` or that script.

---

This is an unofficial fan project, not made, endorsed or supported by Square Enix. Final Fantasy is a trademark of Square Enix. You need your own copy of the game.
"""
    (ROOT / "README.md").write_text(s, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    write()
