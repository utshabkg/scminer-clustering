"""List the files of latex/ to move to or from Overleaf by hand.

Overleaf does not sync with this repository, so files move by hand. The paper lives only in latex/,
and this script copies nothing. It prints the project files, grouped by the Overleaf folder they
belong in, so they can be uploaded straight from latex/.

Two ways to say what Overleaf already has:

  --since COMMIT    Overleaf holds latex/ as of COMMIT (the commit of the last upload, which
                    PROGRESS.md names under Where we stand). Lists the files to upload since then,
                    including uncommitted edits, and the files to delete in Overleaf.
  --overleaf DIR    the paper's folder (3. Project Revision and Further Results) inside a download
                    of the Overleaf project, kept outside the repo. Lists the files that differ,
                    without knowing which side changed them. Diff each one against latex/ and merge
                    any Overleaf edits before uploading.

Usage:
  python scripts/tools/overleaf_package.py --since <commit>
  python scripts/tools/overleaf_package.py --overleaf "$HOME/Downloads/overleaf/3. Project Revision and Further Results"
"""

import argparse
import filecmp
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LATEX = ROOT / "latex"
KEEP_TOP = ["main.tex", "IEEEtran.cls", "references.bib", "numbers_a4.tex", "numbers_large.tex"]
KEEP_DIRS = ["sections", "tables", "figures"]
SKIP_SUFFIX = {".aux", ".log", ".out", ".bbl", ".blg", ".synctex.gz", ".toc"}


def is_project_file(rel):
    parts = Path(rel).parts
    if len(parts) == 1:
        return parts[0] in KEEP_TOP
    return parts[0] in KEEP_DIRS and Path(rel).suffix not in SKIP_SUFFIX


def project_files():
    files = [LATEX / name for name in KEEP_TOP if (LATEX / name).exists()]
    for d in KEEP_DIRS:
        files += [p for p in sorted((LATEX / d).rglob("*")) if p.is_file() and p.suffix not in SKIP_SUFFIX]
    return [p.relative_to(LATEX) for p in files]


def git(*args):
    """Run git in the repo and return its NUL-separated output fields."""
    out = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit(f"git {' '.join(args)} failed: {out.stderr.strip()}")
    return [f for f in out.stdout.split("\0") if f]


def since_commit(commit):
    """Files under latex/ that differ from COMMIT, as (path relative to latex/, kind)."""
    check = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--verify", "--quiet", f"{commit}^{{commit}}"],
                           capture_output=True, text=True)
    if check.returncode != 0:
        sys.exit(f"{commit} is not a commit in this repository")
    fields = git("diff", "--name-status", "--no-renames", "-z", commit, "--", "latex/")
    rows = []
    for status, path in zip(fields[0::2], fields[1::2]):
        rows.append((Path(path).relative_to("latex"), status[0]))
    for path in git("ls-files", "--others", "--exclude-standard", "-z", "--", "latex/"):
        rows.append((Path(path).relative_to("latex"), "A"))
    kinds = {"M": "changed", "A": "new", "T": "changed", "D": "delete"}
    return [(r, kinds.get(s, s)) for r, s in rows if is_project_file(r)]


def against_download(overleaf):
    """Project files that differ from the download, and files only the download has."""
    rows = []
    rel = project_files()
    for r in rel:
        theirs = overleaf / r
        if not theirs.exists():
            rows.append((r, "missing in Overleaf"))
        elif not filecmp.cmp(LATEX / r, theirs, shallow=False):
            rows.append((r, "differs"))
    known = set(rel)
    only_overleaf = sorted(
        p.relative_to(overleaf) for p in overleaf.rglob("*")
        if p.is_file() and p.relative_to(overleaf) not in known
    )
    return rows, only_overleaf


def print_groups(rows):
    groups = {}
    for r, kind in sorted(rows):
        groups.setdefault(r.parent.as_posix(), []).append((r.name, kind))
    for folder, items in groups.items():
        print(f"\n[{'project root' if folder == '.' else folder + '/'}]")
        for name, kind in items:
            print(f"  {name}  ({kind})")


def main():
    ap = argparse.ArgumentParser()
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--since", metavar="COMMIT", help="commit of the last upload to Overleaf")
    src.add_argument("--overleaf", metavar="DIR", help="the paper's folder inside a download of the Overleaf project")
    args = ap.parse_args()

    if args.since:
        rows = since_commit(args.since)
        if not rows:
            print(f"Nothing in latex/ changed since {args.since}.")
            return
        n_up = sum(1 for _, kind in rows if kind != "delete")
        n_del = len(rows) - n_up
        print(f"Since {args.since}: {n_up} file(s) to upload from latex/ into the same Overleaf folder"
              + (f", {n_del} to delete in Overleaf." if n_del else "."))
        print_groups(rows)
        return

    overleaf = Path(args.overleaf).expanduser().resolve()
    if not (overleaf / "main.tex").is_file():
        sys.exit(f"{overleaf} is not the paper's folder (it has no main.tex). Pass the folder"
                 " '3. Project Revision and Further Results' inside the download.")
    rows, only_overleaf = against_download(overleaf)
    if not rows and not only_overleaf:
        print(f"latex/ and {overleaf} hold the same project files.")
        return
    print(f"{len(rows)} project file(s) differ between latex/ and {overleaf}.")
    print("This does not say which side changed them. Diff each one against latex/ and merge any")
    print("Overleaf edits into latex/ before uploading anything.")
    print_groups(rows)
    if only_overleaf:
        print("\nIn the download but not among the project files of latex/ (new on Overleaf, deleted")
        print("here, or outside the project folders such as README.md and archive/):")
        for r in only_overleaf:
            print(f"  {r.as_posix()}")


if __name__ == "__main__":
    main()
