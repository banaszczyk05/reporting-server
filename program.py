import os
import sys

# [AI] Obsługa ścieżki dla wersji .py i .exe (PyInstaller)
if getattr(sys, "frozen", False):
    root = os.path.dirname(os.path.abspath(sys.executable))
else:
    root = os.path.dirname(os.path.abspath(__file__))
# [AI]

input_dir = os.path.join(root, "input")
output_dir = os.path.join(root, "output")

def generate(n):
    sequences = [[0]]

    for size in range(2, n + 1):
        mid = size // 2
        next_sequences = []

        for seq in sequences:
            first = list(seq)
            first.insert(mid, size - 1)
            next_sequences.append(first)

            second = []
            for value in seq:
                second.append(value + 1)
            second.insert(mid, 0)
            next_sequences.append(second)

        sequences = next_sequences

    return sequences

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

input_files = []
for filename in os.listdir(input_dir):
    if filename.startswith("dane") and filename.endswith(".txt"):
        input_files.append(filename)

input_files.sort()

for filename in input_files:
    in_path = os.path.join(input_dir, filename)
    with open(in_path, "r") as f:
        n = int(f.read().strip())

    index = filename[4:-4]
    out_path = os.path.join(output_dir, "wynik." + index)

    sequences = generate(n)

    with open(out_path, "w") as f:
        for seq in sequences:
            parts = []
            for number in seq:
                parts.append(str(number))
            line = " ".join(parts)
            f.write(line + "\n")
            
# [AI] Formatowanie kodu (PEP 8) wykonane przy pomocy AI
