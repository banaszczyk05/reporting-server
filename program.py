from pathlib import Path
from collections.abc import Iterator
import sys


ROOT = Path(sys.executable if getattr(sys, "frozen", False) else __file__).resolve().parent
INPUT = ROOT / "input"
OUTPUT = ROOT / "output"


def generate(size: int) -> Iterator[list[int]]:
    if size == 1:
        yield [0]
        return

    midpoint = size // 2
    for sequence in generate(size - 1):
        yield sequence[:midpoint] + [size - 1] + sequence[midpoint:]
        shifted = [value + 1 for value in sequence]
        yield shifted[:midpoint] + [0] + shifted[midpoint:]


def main() -> None:
    inputs = sorted(INPUT.glob("dane*.txt"))
    if not inputs:
        raise SystemExit(f"Brak plików {INPUT}/dane*.txt")

    OUTPUT.mkdir(parents=True, exist_ok=True)
    for source in inputs:
        index = source.stem.removeprefix("dane")
        result_path = OUTPUT / f"wynik.{index}"
        try:
            n = int(source.read_text(encoding="utf-8").strip())
        except (OSError, ValueError) as error:
            raise SystemExit(f"Nie można odczytać dodatniego n z {source}: {error}") from error
        if n < 1:
            raise SystemExit(f"n w {source} musi być dodatnie")

        with result_path.open("w", encoding="utf-8") as result:
            for sequence in generate(n):
                result.write(" ".join(map(str, sequence)) + "\n")


if __name__ == "__main__":
    main()
