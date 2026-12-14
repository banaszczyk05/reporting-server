# Instrukcje dla agenta

## 1. Kontekst projektu i struktura katalogów
Repozytorium `reporting-server/` służy do rozwiązywania zadań algorytmicznych, uruchamiania skompilowanego programu oraz automatycznego generowania raportów w formacie LaTeX.

* `zadanie.txt` — treść bieżącego zadania algorytmicznego oraz specyfikacja formatu wejścia/wyjścia.
* `input/` — pliki wejściowe (np. `dane3.txt` zawierający wymiar zadania $n$).
* `output/` — pliki wynikowe generowane przez plik wykonywalny (np. `wynik.3`).
* `program` — skompilowany plik wykonywalny realizujący właściwą logikę zadania.
* `program.exe` — skompilowany plik wykonywalny realizujący właściwą logikę zadania.
* `raporty/` — wygenerowane źródła raportów LaTeX (np. `raport3.tex`).
* `raport.py` — skrypt w języku Python parsujący dane z `input/` oraz `output/` i budujący pliki w `raporty/`.
* `uruchom.sh` — główny skrypt powłoki koordynujący wykonanie programu oraz generowanie raportu.
* `program.py` — główny kod źródłowy aplikacji (skompilowany później do pliku `program` lub `program.exe`).
* `.gitignore` — plik określający jakie pliki ma pominąć GIT.
* `PROGRAM.md` — plik z instrukcją jak utworzyć pliki wykonywalne.

---

## 2. Specyfikacja bieżącego zadania (`zadanie.txt`)
* **Problem:** Dla algorytmu szybkiego sortowania (Quicksort) wybierającego jako element osiowy (pivot) element środkowy sortowanego podciągu, należy wyznaczyć wszystkie permutacje liczb ze zbioru $\{0, 1, \dots, n-1\}$, dla których algorytm osiąga pesymistyczną złożoność czasową $O(n^2)$.
* **Wejście (`input/dane3.txt`):** Pojedyncza dodatnia liczba całkowita $n$ określająca wymiar zadania.
* **Wyjście (`output/wynik.3`):** Wszystkie ciągi (permutacje) powodujące złożoność $O(n^2)$, zapisane w osobnych wierszach, z liczbami oddzielonymi pojedynczą spacją.

---

## 3. Zasady pracy i modyfikacji kodu
1. **Zgodność z I/O:** Nie zmieniaj nazw ani ścieżek plików wejściowych i wyjściowych (`dane3.txt`, `wynik.3`), ponieważ skrypt `raport.py` oczekuje ścisłego dopasowania indeksów `N` między `input/`, `output/` oraz `raporty/`.
2. **Bezpieczeństwo potoku (`uruchom.sh`):** Wszelkie zmiany w strukturze wyjścia programu muszą być spójne z parserem w `raport.py`, aby nie przerwać generowania plików `.tex`.
3. **Wydajność i poprawność:**
   * Przed kompilacją pliku `program` upewnij się, że generowane ciągi dla $n$ spełniają warunek najgorszego podziału (pivot w każdym kroku rekurencji jest elementem skrajnym — najmniejszym lub największym w aktualnym podprzedziale).
   * Pamiętaj, że liczba takich permutacji rośnie wykładniczo ($2^{n-1}$ dla standardowego podziału skrajnego), więc zadbaj o odpowiednią złożoność pamięciową i czasową generatora.
4. **Weryfikacja:** Po wprowadzeniu zmian w kodzie źródłowym i ponownej kompilacji pliku `program`, uruchom `./uruchom.sh` i sprawdź, czy plik `output/wynik.3` oraz odpowiadający mu plik w `raporty/` zostały poprawnie utworzone i nie są puste.

---

5. **Kompilacja pliku wykonywalnego (PyInstaller):**
  - Do wygenerowania pliku binarnego `program` (Linux/macOS) lub `program.exe` (Windows) z kodu źródłowego `main.py` użyj narzędzia **PyInstaller** w trybie pojedynczego pliku:
    - Linux/macOS: `pyinstaller --onefile --name program --distpath . main.py`
    - Windows: `pyinstaller --onefile --name program --distpath . main.py`
  - Po zakończeniu kompilacji usuń pliki i katalogi tymczasowe generowane przez PyInstaller (`build/`, `__pycache__/`, `program.spec`), aby utrzymać porządek w repozytorium.
  - Na systemach Linux/macOS upewnij się, że wygenerowany plik ma uprawnienia do uruchamiania (`chmod +x program`).
