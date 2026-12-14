# Budowanie plików wykonywalnych (`program` oraz `program.exe`)

Poniższe polecenia kompilują skrypt `program.py` do pojedynczego pliku wykonywalnego umieszczonego bezpośrednio w bieżącym katalogu (`--distpath .`), a następnie usuwają tymczasowe pliki budowania (`build` oraz `program.spec`).

* **`program.exe`** – plik wykonywalny dla systemu **Windows** (można go zbudować natywnie na Windowsie lub skrośnie na Ubuntu przez Wine).
* **`program`** – natywny plik wykonywalny dla systemu **Linux / Ubuntu** (budowany natywnie na Ubuntu lub pod Windows poprzez WSL).

---

## 1. Budowanie `program.exe` (wersja dla Windows)

### A. Na systemie Windows (natywnie)

**Wymagania wstępne (jednorazowo):**
```bash
pip install pyinstaller
```

**Polecenie budowania (Wiersz poleceń – CMD):**
```cmd
pyinstaller --onefile --distpath . program.py && rmdir /s /q build && del /f /q program.spec
```

**Polecenie budowania (PowerShell):**
```powershell
pyinstaller --onefile --distpath . program.py; Remove-Item -Recurse -Force build, program.spec
```

---

### B. Na systemie Ubuntu (poprzez Wine)

**Wymagania wstępne (jednorazowo):**
```bash
wine ~/.wine/drive_c/users/$USER/AppData/Local/Programs/Python/Python312/python.exe -m pip install pyinstaller
```

**Polecenie budowania:**
```bash
wine ~/.wine/drive_c/users/$USER/AppData/Local/Programs/Python/Python312/python.exe -m PyInstaller --onefile --distpath . program.py && rm -rf build program.spec
```

---

## 2. Budowanie `program` (wersja dla Linux / Ubuntu)

> **Uwaga:** PyInstaller nie wspiera bezpośredniej kompilacji skrośnej z Windowsa na Linuksa. Aby utworzyć binarkę `program` na komputerze z Windows, użyj podsystemu **WSL (Windows Subsystem for Linux)** z zainstalowanym Ubuntu.

### A. Na systemie Ubuntu (natywnie)

**Wymagania wstępne (jednorazowo):**
```bash
pip install pyinstaller
```

**Polecenie budowania:**
```bash
pyinstaller --onefile --distpath . program.py && rm -rf build program.spec
```

---

### B. Na systemie Windows (poprzez WSL – Ubuntu)

**Wymagania wstępne (jednorazowo w terminalu WSL / Ubuntu):**
```bash
wsl bash -c "pip install pyinstaller"
```

**Polecenie budowania (uruchamiane z poziomu CMD / PowerShell w katalogu projektu):**
```bash
wsl bash -c "pyinstaller --onefile --distpath . program.py && rm -rf build program.spec"
```

---

## Dodatkowe opcje (opcjonalnie)
- **Ukrycie okna konsoli (dla aplikacji z GUI na Windows):** dodaj flagę `--noconsole` przed `program.py`.
