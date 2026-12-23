#!/usr/bin/env python3
"""Copy the shared files and calculator into each skill folder.

Agents install one skill folder at a time, so each folder must hold everything
it links to. Edit the originals in shared/ and scripts/, then run this.

    python3 scripts/sync.py          update the copies
    python3 scripts/sync.py --check  exit 1 if a copy is missing, stale or extra
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\(([^)\s#]+)")


def shared_files_for(skill):
    """Every shared file the skill links to, directly or through another shared file."""
    found = set()
    queue = [skill / "SKILL.md"] + sorted((skill / "references").glob("*.md"))
    while queue:
        page = queue.pop()
        for link in LINK.findall(page.read_text(encoding="utf-8")):
            in_shared = page.parent == ROOT / "shared" and "/" not in link
            if not (in_shared or re.match(r"(\.\./)?shared/", link)) or link.startswith("http"):
                continue
            name = link.rsplit("/", 1)[-1]
            if name not in found:
                found.add(name)
                queue.append(ROOT / "shared" / name)
    return found


def wanted():
    """Map each generated file to the original it must match."""
    files = {}
    for skill in sorted(p.parent for p in (ROOT / "skills").glob("*/SKILL.md")):
        for name in shared_files_for(skill):
            files[skill / "shared" / name] = ROOT / "shared" / name
        files[skill / "scripts" / "cre_calc.py"] = ROOT / "scripts" / "cre_calc.py"
        for name in ("LICENSE", "NOTICE"):
            files[skill / name] = ROOT / name
    return files


def problems(files):
    out = ["stale or missing: %s" % copy.relative_to(ROOT) for copy, original in files.items()
           if not copy.exists() or copy.read_bytes() != original.read_bytes()]
    for folder in ("shared", "scripts"):
        out += ["extra: %s" % p.relative_to(ROOT) for p in sorted((ROOT / "skills").glob("*/%s/*" % folder))
                if p.is_file() and p not in files]
    return out


def main(argv):
    files = wanted()
    if argv == ["--check"]:
        found = problems(files)
        print("\n".join(found) or "All copies match.")
        return 1 if found else 0
    for note in problems(files):
        if note.startswith("extra: "):
            (ROOT / note[len("extra: "):]).unlink()
    for copy, original in files.items():
        copy.parent.mkdir(exist_ok=True)
        copy.write_bytes(original.read_bytes())
    print("Synced %d files." % len(files))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
