# Reporting Server

Program generujący permutacje liczb, dla których sortowanie szybkiego sortowania z wyborem elementu środkowego może mieć złożoność kwadratową. Dla każdego pliku wejściowego tworzy plik z wynikami, a następnie raport w formacie LaTeX.

## Wymagania

- Python 3
- (opcjonalnie) skompilowany program `program` dla systemu Linux albo `program.exe` dla Windows

Do uruchomienia skryptów Python nie są potrzebne zewnętrzne biblioteki.

## Dane wejściowe

Umieść pliki w katalogu `input/`, w nazwie używając formatu `daneX.txt`, gdzie `X` jest identyfikatorem zadania. Każdy plik powinien zawierać jedną dodatnią liczbę całkowitą `n` — rozmiar permutacji. W repozytorium znajdują się przykładowe pliki `dane1.txt`–`dane6.txt`.

## Uruchomienie

W katalogu projektu uruchom:

```sh
./uruchom.sh
```

Skrypt użyje wykonywalnego `program`, jeśli jest dostępny; w przeciwnym razie uruchomi `program.py` przez `python3`. Następnie `raport.py` przygotuje raporty na podstawie wygenerowanych wyników.

Możesz też uruchomić kroki osobno:

```sh
python3 program.py
python3 raport.py
```

## Wyniki

Dla wejścia `input/daneX.txt` program zapisuje:

- `output/wynik.X` — wygenerowane ciągi liczb, po jednym w każdym wierszu;
- `raporty/raportX.tex` — raport LaTeX zawierający wartość `n`, liczbę wyników i ich treść.

Liczby w każdym ciągu są oddzielone spacjami. Program tworzy katalogi wynikowe, jeśli ich brakuje.

## Budowanie plików wykonywalnych

Instrukcje budowania `program` dla Linuksa i `program.exe` dla Windows znajdują się w [PROGRAM.md](PROGRAM.md). Do kompilacji używany jest PyInstaller.
