# .qgz → spakowany plik projektu (QGZ)

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **4** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bqgz(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| QGZ Bundled project format | Spakowany format QGZ | okno „Opcje” → grupa „Pliki projektu” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| QGIS project files (*.qgs *.qgz) | Pliki projektu QGIS (*.qgs *.qgz) | okno „Opcje” (tekst ustawiany w kodzie) | [qgsoptions.cpp](https://github.com/qgis/QGIS/blob/master/src/app/options/qgsoptions.cpp#L2286) |
| Project files (*.qgs *.qgz *.QGS *.QGZ) | Pliki projektu (*.qgs *.qgz *.QGS *.QGZ) | okno „Opcje” (tekst ustawiany w kodzie) | [qgsoptions.cpp](https://github.com/qgis/QGIS/blob/master/src/app/options/qgsoptions.cpp#L2167) |
| Path to a QGIS project file (*.qgs or *.qgz), if specified it will override the query string MAP argument and the QGIS_PROJECT_FILE environment variable. | Ścieżka do pliku projektu QGIS (*.qgs lub *.qgz), jeśli zostanie podana, ma pierwszeństwo przed argumentem MAP w ciągu znaków zapytania oraz zmienną środowiskową QGIS_PROJECT_FILE. | kod programu (bez przypisanej klasy) | [qgis_mapserver.cpp](https://github.com/qgis/QGIS/blob/master/src/server/qgis_mapserver.cpp#L568) |
