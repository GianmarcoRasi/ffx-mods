"""Download release files listed in catalogue/releases.json into releases/ (git-ignored).

    python scripts/fetch_releases.py NAME ...    the files of these projects
    python scripts/fetch_releases.py --all       every file, about 3.4 GB

Files already there at the right size are skipped, so it can be run again after an interruption.
Nothing that is downloaded is ever run or unpacked.
"""
import json, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def fetch(a):
    dest = ROOT / "releases" / a["project"] / a["tag"].replace("/", "_") / a["name"]
    if dest.exists() and dest.stat().st_size == a["size"]:
        return None
    part = dest.with_name(dest.name + ".part")
    for attempt in range(3):
        try:
            dest.parent.mkdir(parents=True, exist_ok=True)
            with urllib.request.urlopen(a["url"], timeout=60) as r, open(part, "wb") as f:
                while chunk := r.read(1 << 20):
                    f.write(chunk)
            if part.stat().st_size != a["size"]:
                raise OSError(f"got {part.stat().st_size} bytes, expected {a['size']}")
            part.replace(dest)
            return None
        except OSError as e:
            error = e
    return f"{a['project']} {a['name']}: {error}"


assets = json.loads((ROOT / "catalogue" / "releases.json").read_text(encoding="utf-8"))
names = sys.argv[1:]
if not names:
    sys.exit(__doc__)
if names != ["--all"]:
    unknown = set(names) - {a["project"] for a in assets}
    if unknown:
        sys.exit("No release files listed for: " + ", ".join(sorted(unknown)))
    assets = [a for a in assets if a["project"] in names]
with ThreadPoolExecutor(8) as ex:
    failed = [e for e in ex.map(fetch, assets) if e]
print(f"{len(assets) - len(failed)} of {len(assets)} release files present")
for e in failed:
    print("FAILED", e)
sys.exit(bool(failed))
