# Python console → konsola Pythona

Status: **do potwierdzenia**, pewność: wysoka. Rozbieżność z obecnym tłumaczeniem: tak (szac. 4 tekstów do poprawy).

Tekstów QGIS zawierających termin: **9** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bPython[\s\-]*console(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Python Console | Konsola Pythona | Okno główne QGIS → menu „Wtyczki” (także pasek narzędzi „Wtyczki”) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Python Console | Konsola Pythona | kod: klasa `PythonConsole` | — |
| Python Console Help | Pomoc Konsoli Pythona | kod: klasa `PythonConsole` | — |
| Python Console Settings | Ustawienia konsoli Pythona | kod: klasa `SettingsDialogPythonConsole` | — |
| Python Console: Save file | Konsola Pytona: Zapisz plik | kod: klasa `PythonConsole` | — |
| Python Console: Save File | Konsola Pytona: Zapisz plik | kod: klasa `PythonConsole` | — |
| Failed to open Python console: | Otwarcie konsoli Pytona nie powiodło się: | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L3381) |
| A command entered in the Python console caused QGIS to crash. | Polecenie wprowadzone w konsoli Python spowodowało awarię QGIS. | kod: klasa `QgsCrashDialog` | [qgscrashdialog.cpp](https://github.com/qgis/QGIS/blob/master/src/crashhandler/qgscrashdialog.cpp#L99) |
| QGIS Python Console ====================================== The console is a Python interpreter that allows you to execute python commands. Modules from QGIS (analysis, core, gui, 3d) and Qt (QtCore, QtGui, QtNetwork, QtWidgets, QtXml) as well as Python's math,… | Konsola Pythona QGIS ====================================== Konsola jest interpreterem Pythona, który umożliwia wykonywanie poleceń Pythona. Moduły z QGIS (analysis, core, gui, 3d) i Qt (QtCore, QtGui, QtNetwork, QtWidgets, QtXml), a także moduły Pythona: math… | kod: klasa `PythonConsole` | — |
