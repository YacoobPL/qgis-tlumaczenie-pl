# backup → kopia zapasowa

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **8** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bbackup(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| (backup: %1) | (kopia zapasowa: %1) | kod programu (bez przypisanej klasy) | [qgsauthguiutils.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/auth/qgsauthguiutils.cpp#L338) |
| (database backup: %1) | (kopia zapasowa bazy danych: %1) | kod programu (bez przypisanej klasy) | [qgsauthguiutils.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/auth/qgsauthguiutils.cpp#L250) |
| Keep backup of current database | Zachowaj kopię zapasową aktualnej bazy danych | okno „Resetuj główne hasło” | [qgsauthmasterpassresetdialog.ui](https://github.com/qgis/QGIS/blob/master/src/ui/auth/qgsauthmasterpassresetdialog.ui) |
| Unable to create backup file %1 | Nie można utworzyć pliku kopii zapasowej %1 | kod: klasa `QgsProject` | [qgsproject.cpp](https://github.com/qgis/QGIS/blob/master/src/core/project/qgsproject.cpp#L3661) |
| Failed to backup authentication database | Nie powiodło się utworzenie kopii zapasowej bazy danych uwierzytelniania | kod: klasa `QgsAuthManager` | [qgsauthmanager.cpp](https://github.com/qgis/QGIS/blob/master/src/core/auth/qgsauthmanager.cpp#L1845) |
| Do you want to open the backup file %1 instead? | Czy chcesz zamiast tego otworzyć plik kopii zapasowej %1 ? | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L6684) |
| Master password reset: could not remove old database backup | Resetowanie hasła głównego: nie udało się usunąć starej kopii zapasowej bazy danych | kod: klasa `QgsAuthManager` | [qgsauthmanager.cpp](https://github.com/qgis/QGIS/blob/master/src/core/auth/qgsauthmanager.cpp#L901) |
| Please note that building internal pyramids could corrupt your image - always make a backup of your data first! | Zauważ, że budując wewnętrzne piramidy możesz uszkodzić obraz - zawsze na początku utwórz kopię danych! | okno „Właściwości warstwy rastrowej” (tekst ustawiany w kodzie) | [qgsrasterlayerproperties.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/raster/qgsrasterlayerproperties.cpp#L370) |
