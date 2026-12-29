# GCP / ground control point → punkt dostosowania (GCP); punkt kontrolny (check point) – tylko dla punktów do kontroli

Status: **do dyskusji**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **23** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `(?-i:\bGCP\b)|\bground[\s\-]*control[\s\-]*point(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| GCP file | Plik punktów kontrolnych | kod: klasa `QgsGeoreferencerMainWindow` | [qgsgeorefmainwindow.cpp](https://github.com/qgis/QGIS/blob/master/src/app/georeferencer/qgsgeorefmainwindow.cpp#L906) |
| GCP table | Tabela punktów kontrolnych | okno „Georeferencer” | [qgsgeorefpluginguibase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgsgeorefpluginguibase.ui) |
| Add GCP Point | Dodaj punkt kontrolny | okno „Georeferencer” → menu „Edytuj” (także pasek narzędzi „Edytuj”) | [qgsgeorefpluginguibase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgsgeorefpluginguibase.ui) |
| Add GCP point | Dodaj punkt kontrolny | okno „Georeferencer” → menu „Edytuj” (także pasek narzędzi „Edytuj”) | [qgsgeorefpluginguibase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgsgeorefpluginguibase.ui) |
| Move GCP Point | Przesuń punkt kontrolny | okno „Georeferencer” → menu „Edytuj” (także pasek narzędzi „Edytuj”) | [qgsgeorefpluginguibase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgsgeorefpluginguibase.ui) |
| Move GCP point | Przesuń punkt kontrolny | okno „Georeferencer” → menu „Edytuj” (także pasek narzędzi „Edytuj”) | [qgsgeorefpluginguibase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgsgeorefpluginguibase.ui) |
| Load GCP points | Wczytaj punkty kontrolne | okno „Georeferencer” → menu „Plik” (także pasek narzędzi „Plik”) | [qgsgeorefpluginguibase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgsgeorefpluginguibase.ui) |
| Load GCP Points | Wczytaj punkty kontrolne | kod: klasa `QgsGeoreferencerMainWindow` | [qgsgeorefmainwindow.cpp](https://github.com/qgis/QGIS/blob/master/src/app/georeferencer/qgsgeorefmainwindow.cpp#L906) |
| Save GCP Points | Zapisz punkty kontrolne | kod: klasa `QgsGeoreferencerMainWindow` | [qgsgeorefmainwindow.cpp](https://github.com/qgis/QGIS/blob/master/src/app/georeferencer/qgsgeorefmainwindow.cpp#L925) |
| Save GCP points | Zapisz punkty kontrolne | okno „Ustawienia transformacji” | [qgstransformsettingsdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgstransformsettingsdialogbase.ui) |
| Delete GCP Point | Usuń punkt kontrolny | okno „Georeferencer” → menu „Edytuj” (także pasek narzędzi „Edytuj”) | [qgsgeorefpluginguibase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgsgeorefpluginguibase.ui) |
| Delete GCP point | Usuń punkt kontrolny | okno „Georeferencer” → menu „Edytuj” (także pasek narzędzi „Edytuj”) | [qgsgeorefpluginguibase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgsgeorefpluginguibase.ui) |
| Load GCP Points… | Wczytaj punkty kontrolne… | okno „Georeferencer” → menu „Plik” (także pasek narzędzi „Plik”) | [qgsgeorefpluginguibase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgsgeorefpluginguibase.ui) |
| Save GCP points? | Zapisać punkty kontrolne? | kod: klasa `QgsGeoreferencerMainWindow` | [qgsgeorefmainwindow.cpp](https://github.com/qgis/QGIS/blob/master/src/app/georeferencer/qgsgeorefmainwindow.cpp#L1649) |
| Suppress GCP info | Pomiń informacje punktów kontrolnych | kod: klasa `gdalinfo` | — |
| Save GCP Points as… | Zapisz punkty kontrolne jako… | okno „Georeferencer” → menu „Plik” (także pasek narzędzi „Plik”) | [qgsgeorefpluginguibase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgsgeorefpluginguibase.ui) |
| Save GCP points as… | Zapisz punkty kontrolne jako… | okno „Georeferencer” → menu „Plik” (także pasek narzędzi „Plik”) | [qgsgeorefpluginguibase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgsgeorefpluginguibase.ui) |
| GCP file successfully loaded. | Wczytano plik punktów kontrolnych. | kod: klasa `QgsGeoreferencerMainWindow` | [qgsgeorefmainwindow.cpp](https://github.com/qgis/QGIS/blob/master/src/app/georeferencer/qgsgeorefmainwindow.cpp#L917) |
| Could not open GCP points file %1. | Nie można otworzyć pliku punktów kontrolnych „%1”. | kod programu (bez przypisanej klasy) | [qgsgcplist.cpp](https://github.com/qgis/QGIS/blob/master/src/app/georeferencer/qgsgcplist.cpp#L188) |
| No GCP points are available to save. | Brak punktów kontrolnych do zapisania. | kod: klasa `QgsGeoreferencerMainWindow` | [qgsgeorefmainwindow.cpp](https://github.com/qgis/QGIS/blob/master/src/app/georeferencer/qgsgeorefmainwindow.cpp#L925) |
| Could not write to GCP points file %1. | Nie można zapisać pliku punktów kontrolnych „%1”. | kod programu (bez przypisanej klasy) | [qgsgcplist.cpp](https://github.com/qgis/QGIS/blob/master/src/app/georeferencer/qgsgcplist.cpp#L177) |
| Reset georeferencer and clear all GCP points? | Wyczyścić Georeferencer i usunąć wszystkie punkty kontrolne? | kod: klasa `QgsGeoreferencerMainWindow` | [qgsgeorefmainwindow.cpp](https://github.com/qgis/QGIS/blob/master/src/app/georeferencer/qgsgeorefmainwindow.cpp#L235) |
| Failed to compute GCP transform: Transform is not solvable. | Nie można wyznaczyć transformacji na podstawie punktów kontrolnych. Układ równań nie ma rozwiązania. | kod: klasa `QgsGeoreferencerMainWindow` | [qgsgeorefmainwindow.cpp](https://github.com/qgis/QGIS/blob/master/src/app/georeferencer/qgsgeorefmainwindow.cpp#L1769) |
