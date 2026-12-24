"""Check every project in registry.json for updates, and fetch them if asked.

    python scripts/update.py                    say what has a newer version, change nothing
    python scripts/update.py --apply            also move those projects to the newest version
    python scripts/update.py --apply NAME ...   only these (our name or the official one)

--apply also clones a registered project that is missing, refreshes catalogue/releases.json and rewrites
README.md. It never commits, and it skips a project that has local changes. Run scripts/fetch_releases.py
afterwards for new release files. Reading releases needs the GitHub command line tool (gh), signed in.
"""
import argparse, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

import readme
from readme import ROOT, folder, load

ENV = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}


def run(*cmd):
    p = subprocess.run(cmd, capture_output=True, encoding="utf-8", errors="replace", env=ENV)
    if p.returncode:
        raise RuntimeError((p.stderr or p.stdout).strip()[-300:])
    return p.stdout.strip()


def git(path, *args):
    return run("git", "-c", "core.longpaths=true", "-C", str(path), *args)


def check(p):
    """Return (state, newest commit); state is current, new, missing or an error."""
    try:
        newest = run("git", "ls-remote", p["url"], "HEAD").split()[0]
        path = folder(p)
        if not (path / ".git").exists():
            return "missing", newest
        return ("current" if git(path, "rev-parse", "HEAD") == newest else "new"), newest
    except (RuntimeError, IndexError) as e:
        return f"ERROR {e}", None


def move(p, state, newest):
    path = folder(p)
    try:
        if state == "missing":
            shallow = ["--depth", "1"] if p["collection"] == "mods" else []
            run("git", "clone", "-q", "-c", "core.longpaths=true", *shallow, p["url"], str(path))
            return "cloned"
        if git(path, "status", "--porcelain", "--untracked-files=no"):
            return "SKIPPED, it has local changes"
        if p["collection"] == "mods":
            git(path, "fetch", "-q", "--depth", "1", "origin", newest)
            git(path, "checkout", "-q", "--detach", newest)
        else:
            git(path, "pull", "-q", "--ff-only")
            if (path / ".gitmodules").exists():
                git(path, "submodule", "update", "--init", "--depth", "1")
        return "updated"
    except RuntimeError as e:
        return f"ERROR {e}"


def releases(p):
    """The newest release's files, or None if they couldn't be read."""
    if p["collection"] != "mods" or "github.com" not in p["url"]:
        return []
    try:
        found = json.loads(run("gh", "api", f"repos/{p['official']}/releases?per_page=1"))
    except (RuntimeError, OSError) as e:
        print(f"ERROR releases of {p['name']}: {e}")
        return None
    return [{"project": p["name"], "tag": r["tag_name"], "published": r["published_at"], "name": a["name"],
             "size": a["size"], "url": a["browser_download_url"]} for r in found for a in r["assets"]]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    projects = load("registry.json")["projects"]
    unknown = [n for n in a.names if not any(n in (p["name"], p["official"]) for p in projects)]
    if unknown:
        sys.exit("Not in registry.json: " + ", ".join(unknown))
    chosen = [p for p in projects if not a.names or p["name"] in a.names or p["official"] in a.names]
    failed = False
    with ThreadPoolExecutor(8) as ex:
        states = list(ex.map(check, chosen))
        todo = [(p, s, n) for p, (s, n) in zip(chosen, states) if s in ("new", "missing")]
        results = list(ex.map(lambda t: move(*t), todo)) if a.apply else [s for _, s, _ in todo]
        for p, (s, _) in zip(chosen, states):
            if s.startswith("ERROR"):
                print(f"{p['name']}: {s}")
                failed = True
        for (p, _, _), r in zip(todo, results):
            print(f"{p['name']}: {r}")
            failed |= r.startswith("ERROR")
        print(f"{len(chosen)} checked, {len(todo)} with something new")
        if a.apply:
            found = dict(zip((p["name"] for p in chosen), ex.map(releases, chosen)))
            failed |= None in found.values()
            old = load("catalogue/releases.json")
            keep = [r for r in old if found.get(r["project"]) is None]
            new = keep + [r for rs in found.values() if rs for r in rs]
            order = {p["name"]: i for i, p in enumerate(projects)}
            new.sort(key=lambda r: (order[r["project"]], r["name"].lower()))
            (ROOT / "catalogue" / "releases.json").write_text(json.dumps(new, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
            readme.write()
    sys.exit(failed)


if __name__ == "__main__":
    main()
