# IDW (inverse distance weighting) → interpolacja IDW (metoda odwrotnych odległości)

Status: **do dyskusji**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **11** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\binverse[\s\-]*distance[\s\-]*weighting(?:s|es|ed|d|ing)?\b|(?-i:\bIDW\b)`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Interpolated IDW | Interpolowany raster (IDW) | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| IDW interpolation | Interpolacja IDW | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmidwinterpolation.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmidwinterpolation.cpp#L40) |
| Interpolated (IDW) | Interpolowany raster (IDW) | kod: klasa `GridInverseDistance` | — |
| Interpolated (IDW with NN search) | Interpolowany (IDW z wyszukiwaniem NN) | kod: klasa `GridInverseDistanceNearestNeighbor` | — |
| Power coefficient for IDW interpolation | Współczynnik potęgowy interpolacji IDW | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Interpolate (Inverse distance weighting) | Interpolacja (metoda odwrotnych odległości) | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | — |
| Grid (IDW with nearest neighbor searching) | Siatka (IDW z wyszukiwaniem najbliższego sąsiada) | kod: klasa `GridInverseDistanceNearestNeighbor` | — |
| Generates an Inverse Distance Weighted (IDW) interpolation from vector layers. | Generuje interpolację metodą ważonych odwrotnych odległości (IDW) na podstawie warstw wektorowych. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmidwinterpolation.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmidwinterpolation.cpp#L60) |
| Rapidly fills 'no data' cells (NULLs) of a raster map with interpolated values (IDW). | Szybko wypełnia komórki mapy rastrowej oznaczone jako 'brak danych' (NULL) wartościami interpolowanymi metodą IDW. | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| For each point, the algorithm finds the specified number of nearest ground-classified points (classification value 2) and interpolates the ground elevation from them using inverse distance weighting. | Dla każdego punktu algorytm znajduje określoną liczbę najbliższych punktów sklasyfikowanych jako grunt (wartość klasyfikacji 2) i na ich podstawie interpoluje wysokość gruntu metodą ważonych odwrotnych odległości. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmpdalheightabovegroundnearestneighbour.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/pdal/qgsalgorithmpdalheightabovegroundnearestneighbour.cpp#L58) |
| This algorithm generates an Inverse Distance Weighted (IDW) interpolation surface raster from one or more vector layers. IDW calculates cell values using a linearly weighted combination of sample points. The weighting is an inverse function of distance, meanin… | Ten algorytm generuje raster powierzchni interpolowanej metodą ważonych odwrotnych odległości (IDW) na podstawie jednej lub więcej warstw wektorowych. IDW oblicza wartości komórek przy użyciu liniowo ważonej kombinacji punktów próbkowania. Waga jest odwrotną f… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmidwinterpolation.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmidwinterpolation.cpp#L65) |
