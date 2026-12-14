#!/usr/bin/env python3
"""Generate permutations whose middle element is extreme at every step."""

from pathlib import Path
from collections.abc import Iterator
import sys


ROOT = Path(sys.executable if getattr(sys, "frozen", False) else __file__).resolve().parent
INPUT = ROOT / "input" / "dane3.txt"
OUTPUT = ROOT / "output" / "wynik.3"


def generate(size: int) -> Iterator[list[int]]:
    """Yield sequences with an extreme value at the midpoint at each step."""
    if size == 1:
        yield [0]
        return

    midpoint = size // 2
    for sequence in generate(size - 1):
        yield sequence[:midpoint] + [size - 1] + sequence[midpoint:]
        shifted = [value + 1 for value in sequence]
        yield shifted[:midpoint] + [0] + shifted[midpoint:]


def main() -> None:
    try:
        n = int(INPUT.read_text(encoding="utf-8").strip())
    except (OSError, ValueError) as error:
        raise SystemExit(f"Nie można odczytać dodatniego n z {INPUT}: {error}") from error
    if n < 1:
        raise SystemExit("n musi być dodatnie")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8") as result:
        for sequence in generate(n):
            result.write(" ".join(map(str, sequence)) + "\n")


if __name__ == "__main__":
    main()
