# virtual raster (VRT) → raster wirtualny (VRT)

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 3 tekstów do poprawy).

Tekstów QGIS zawierających termin: **8** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `(?-i:\bVRT\b)|\bvirtual[\s\-]*raster(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| VRT files | Pliki VRT | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | — |
| VRT Tiles | Kafle VRT | okno „Zapisz warstwę rastrową jako” | [qgsrasterlayersaveasdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsrasterlayersaveasdialogbase.ui) |
| Create VRT | Twórz VRT | okno „Zapisz warstwę rastrową jako” | [qgsrasterlayersaveasdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsrasterlayersaveasdialogbase.ui) |
| Build virtual raster | Twórz wirtualny raster | kod: klasa `buildvrt` | — |
| Create "unioned" VRT | Utwórz "scalony" VRT | kod: klasa `Datasources2Vrt` | — |
| VRT - Virtual Datasource | VRT - Virtual Datasource | kod programu (bez przypisanej klasy) | [qgsogrproviderutils.cpp](https://github.com/qgis/QGIS/blob/master/src/core/providers/ogr/qgsogrproviderutils.cpp#L456) |
| Failed to create virtual raster layer | Nie udało się utworzyć wirtualnej warstwy rastrowej | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmvirtualrastercalculator.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmvirtualrastercalculator.cpp#L180) |
| Add alpha mask band to VRT when source raster has none | Dodaj kanał alfa maski do VRT, gdy raster źródłowy nie ma żadnego | kod: klasa `buildvrt` | — |
