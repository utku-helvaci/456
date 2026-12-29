#!/usr/bin/env python3
"""Writes gen/*.tex: the step pictures and tables of the notes, drawn from real runs of the algorithms."""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODULES = ["gen_front"] + sorted(p.stem for p in HERE.glob("gen_*.py") if p.stem != "gen_front")


def main():
    out = HERE / "gen"
    out.mkdir(exist_ok=True)
    new = {}
    for m in MODULES:
        for k, v in importlib.import_module(m).OUT.items():
            assert k not in new, f"two pictures with the name {k}"
            new[k] = v
    for f in out.glob("*.tex"):
        if f.stem not in new:
            f.unlink()
    for k, s in new.items():
        p = out / f"{k}.tex"
        s = s.rstrip("\n") + "%\n"
        if not p.exists() or p.read_text(encoding="utf-8") != s:
            p.write_text(s, encoding="utf-8")
    print(f"figures: {len(new)} files in gen/")


if __name__ == "__main__":
    sys.exit(main())
