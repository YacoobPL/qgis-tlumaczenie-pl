# DTM → NMT (numeryczny model terenu)

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. None tekstów do poprawy).

Tekstów QGIS zawierających termin: **3** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `(?-i:\bDTM\b)`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| DTM from contours | NMT z warstwic | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| DTM filter (slope-based) | Filtr NMT (oparty na nachyleniu) | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmrasterdtmslopebasedfilter.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmrasterdtmslopebasedfilter.cpp#L38) |
| This algorithm can be used to filter a Digital Elevation Model in order to classify its cells into ground and object (non-ground) cells. The tool uses concepts as described by Vosselman (2000) and is based on the assumption that a large height difference betwe… | Ten algorytm służy do filtrowania numerycznego modelu terenu w celu sklasyfikowania jego komórek jako komórek gruntu lub obiektów (niebędących gruntem). Narzędzie wykorzystuje koncepcje opisane przez Vosselmana (2000) i opiera się na założeniu, że duża różnica… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmrasterdtmslopebasedfilter.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmrasterdtmslopebasedfilter.cpp#L58) |
