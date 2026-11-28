r"""Count the words of the abstract as a reader sees them: each \V{key} replaced by its value.

Usage: python scripts/tools/abstract_words.py [latex/sections/00_abstract.tex] [-v]
IEEE suggests 150 to 250 words. -v also prints the rendered text.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main():
    args = [a for a in sys.argv[1:] if a != "-v"]
    src = Path(args[0]) if args else ROOT / "latex" / "sections" / "00_abstract.tex"
    vals = {}
    for f in ("numbers_a4.tex", "numbers_large.tex"):
        p = ROOT / "latex" / f
        if p.exists():
            for k, v in re.findall(r"\\csname v@([^\\]+)\\endcsname\{([^}]*)\}", p.read_text()):
                vals[k] = v.replace(r"\textrm{-}", "-")
    t = src.read_text()
    m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", t, re.S)
    t = m.group(1) if m else t
    t = re.sub(r"\\V\{([^}]+)\}", lambda x: vals.get(x.group(1), "??" + x.group(1)), t)
    t = re.sub(r"\\[a-zA-Z]+", "", t.replace("~", " ").replace("$", "")).replace("{", "").replace("}", "")
    words = t.split()
    print(f"{len(words)} words")
    if "-v" in sys.argv:
        print(" ".join(words))


if __name__ == "__main__":
    main()
