import os

root = os.path.dirname(os.path.abspath(__file__))
input_dir = os.path.join(root, "input")
output_dir = os.path.join(root, "output")
reports_dir = os.path.join(root, "raporty")

if not os.path.exists(reports_dir):
    os.makedirs(reports_dir)

input_files = []
for filename in os.listdir(input_dir):
    if filename.startswith("dane") and filename.endswith(".txt"):
        input_files.append(filename)

input_files.sort()

for filename in input_files:
    index = filename[4:-4]

    in_path = os.path.join(input_dir, filename)
    out_path = os.path.join(output_dir, "wynik." + index)
    report_path = os.path.join(reports_dir, "raport" + index + ".tex")

    with open(in_path, "r", encoding="utf-8") as f:
        n = f.read().strip()

    with open(out_path, "r", encoding="utf-8") as f:
        rows = f.read().splitlines()

    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\\documentclass[10pt]{article}\n")
        f.write("\\usepackage[margin=1.5cm]{geometry}\n")
        f.write("\\usepackage[T1]{fontenc}\n")
        f.write("\\usepackage[utf8]{inputenc}\n")
        f.write("\\usepackage{verbatim}\n")
        f.write("\\begin{document}\n")
        f.write("\\section*{Wyniki dla n=" + n + "}\n")
        f.write("Liczba wygenerowanych permutacji: " + str(len(rows)) + ".\n")
        f.write("\\begin{verbatim}\n")
        for line in rows:
            f.write(line + "\n")
        f.write("\\end{verbatim}\n")
        f.write("\\end{document}\n")
        
# [AI] Formatowanie kodu (PEP 8) wykonane przy pomocy AI
