#!/usr/bin/env python3
"""Generate a compact LaTeX report for every input/output pair."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "input"
OUTPUT = ROOT / "output"
REPORTS = ROOT / "raporty"

def tex_escape(value: str) -> str:
    return value.replace("\\", r"\textbackslash{}").replace("_", r"\_").replace("%", r"\%")

def main() -> None:
    REPORTS.mkdir(exist_ok=True)
    inputs = sorted(INPUT.glob("dane*.txt"))
    if not inputs:
        raise SystemExit("Brak plików input/dane*.txt")
    for source in inputs:
        match = re.fullmatch(r"dane(\w+)\.txt", source.name)
        if not match:
            continue
        index = match.group(1)
        result = OUTPUT / f"wynik.{index}"
        if not result.is_file():
            raise SystemExit(f"Brak pliku {result.relative_to(ROOT)}")
        n = source.read_text(encoding="utf-8").strip()
        rows = result.read_text(encoding="utf-8").splitlines()
        body = "\n".join(tex_escape(line) for line in rows)
        report = rf"""\documentclass[10pt]{{article}}
\usepackage[margin=1.5cm]{{geometry}}
\usepackage[T1]{{fontenc}}
\usepackage[utf8]{{inputenc}}
\usepackage{{verbatim}}
\begin{{document}}
\section*{{Wyniki dla n={tex_escape(n)}}}
Liczba wygenerowanych permutacji: {len(rows)}.
\begin{{verbatim}}
{body}
\end{{verbatim}}
\end{{document}}
"""
        (REPORTS / f"raport{index}.tex").write_text(report, encoding="utf-8")

if __name__ == "__main__":
    main()
