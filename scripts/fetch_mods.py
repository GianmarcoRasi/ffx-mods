"""Download the installable files listed in catalogue/releases.json into mods/ (git-ignored).

    python scripts/fetch_mods.py              every file that isn't there yet
    python scripts/fetch_mods.py NAME ...     only these projects

Files are kept as their authors publish them, in mods/<name>/<version>/, and nothing is unpacked or started.
What isn't installed on Windows is left out: Linux and Mac versions, source archives, checksums and notes.
"""
import hashlib, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

from readme import ROOT, load

NOT_INSTALLED = re.compile(r"linux|darwin|haddock|-source\.|^vbf-fs-|sha256|provenance|LauncherUpdate|-delta\.|WebView2Runtime|\.(json|md|txt|py)$", re.I)


def installable(a):
    return not NOT_INSTALLED.search(a["name"])


def fetch(a):
    dest = ROOT / "mods" / a["project"] / a["tag"].replace("/", "_") / a["name"]
    if dest.exists() and dest.stat().st_size == a["size"]:
        return "there", None
    part = dest.with_name(dest.name + ".part")
    for _ in range(3):
        try:
            dest.parent.mkdir(parents=True, exist_ok=True)
            sha = hashlib.sha256()
            with urllib.request.urlopen(a["url"], timeout=60) as r, open(part, "wb") as f:
                while chunk := r.read(1 << 20):
                    f.write(chunk)
                    sha.update(chunk)
            if part.stat().st_size != a["size"] or a.get("sha256") not in (None, sha.hexdigest()):
                part.unlink()
                raise OSError("its size or checksum doesn't match, so it was thrown away")
            part.replace(dest)
            return "checked" if a.get("sha256") else "unchecked", None
        except OSError as e:
            error = e
    return "failed", f"ERROR {a['project']} {a['name']}: {error}"


def main():
    names = set(sys.argv[1:])
    if names & {"-h", "--help"}:
        sys.exit(__doc__)
    files = [a for a in load("catalogue/releases.json") if installable(a)]
    if unknown := names - {a["project"] for a in files}:
        sys.exit("No installable files listed for: " + ", ".join(sorted(unknown)))
    files = [a for a in files if not names or a["project"] in names]
    with ThreadPoolExecutor(8) as ex:
        results = list(ex.map(fetch, files))
    count = lambda s: sum(r == s for r, _ in results)
    print(f"{len(files)} files: {count('there')} already there, {count('checked')} downloaded with a matching checksum, "
          f"{count('unchecked')} downloaded with no published checksum, {count('failed')} failed")
    for _, error in results:
        if error:
            print(error)
    sys.exit(bool(count("failed")))


if __name__ == "__main__":
    main()
