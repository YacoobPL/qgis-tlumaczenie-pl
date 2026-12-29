# time series → szereg czasowy

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **7** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\btime[\s\-]*series(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Time-series output | Wynik w postaci szeregu czasowego | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Exports space time raster dataset as VTK time series | Eksportuje zestaw rastrowych danych czasoprzestrzennych jako szereg czasowy VTK | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Export time series values from points of a mesh dataset | Eksportuj wartości szeregów czasowych z punktów siatki | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmexportmesh.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmexportmesh.cpp#L1502) |
| mesh,time series,temporal,points,extract,csv,table,sample | siatka,szereg czasowy,czasowy,punkty,wyodrębnij,csv,tabela,próbka | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmexportmesh.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmexportmesh.cpp#L1507) |
| Extracts a mesh dataset's time series values from points contained in a vector layer. | Wyodrębnia wartości szeregów czasowych zestawu danych siatki w punktach zawartych w warstwie wektorowej. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmexportmesh.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmexportmesh.cpp#L1530) |
| If the dataset contains multiple rasters belonging to a time series, specify the field that contains the time information, the type of the field can be any type that can be converted to a timestamp. | Jeśli zestaw danych zawiera wiele rastrów należących do szeregu czasowego, wskaż pole zawierające informacje o czasie. Pole może być dowolnego typu, który można przekształcić na znacznik czasu. | okno „Ustawienia czasowe rastrów Postgis” → grupa „Parametry czasu” | [qgspostgresrastertemporalsettingswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgspostgresrastertemporalsettingswidgetbase.ui) |
| This algorithm extracts mesh's dataset time series values from points contained in a vector layer. If the time step is kept to its default value (0 hours), the time step used is the one of the two first datasets of the first selected dataset group. | Algorytm wyodrębnia wartości szeregów czasowych zbioru danych siatki z punktów zawartych w warstwie wektorowej. Jeśli krok czasowy jest ustawiony na wartość domyślną (0 godzin), używanym krokiem czasowym jest jeden z dwóch pierwszych zbiorów danych pierwszej w… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmexportmesh.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmexportmesh.cpp#L1522) |
