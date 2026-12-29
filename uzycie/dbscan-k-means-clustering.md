# DBSCAN / K-means clustering → Grupowanie metodą DBSCAN; Grupowanie metodą k-średnich

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 4 tekstów do poprawy).

Tekstów QGIS zawierających termin: **6** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `(?-i:\bDBSCAN\b)|\bK[\s\-]*means[\s\-]*clustering(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| DBSCAN clustering | Klastry metodą DBSCAN | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmdbscanclustering.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmdbscanclustering.cpp#L37) |
| K-means clustering | Klastry K-średnich | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmkmeansclustering.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmkmeansclustering.cpp#L40) |
| ST-DBSCAN clustering | Klastry metodą ST-DBSCAN | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmstdbscanclustering.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmstdbscanclustering.cpp#L35) |
| Treat border points as noise (DBSCAN*) | Traktuj punkty graniczne jako szum (DBSCAN*) | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmdbscanclustering.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmdbscanclustering.cpp#L66) |
| Clusters point features based on a 2D implementation of spatiotemporal density-based clustering of applications with noise (ST-DBSCAN) algorithm. | Grupuje obiekty punktowe na podstawie dwuwymiarowej implementacji algorytmu ST-DBSCAN (algorytm grupowania oparty na gęstości dla danych przestrzenno-czasowych z klasyfikacją szumu). | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmstdbscanclustering.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmstdbscanclustering.cpp#L89) |
| This algorithm clusters point features based on a 2D implementation of Density-based spatial clustering of applications with noise (DBSCAN) algorithm. The algorithm requires two parameters, a minimum cluster size (“minPts”), and the maximum distance allowed be… | Ten algorytm grupuje obiekty punktowe przy użyciu implementacji 2D algorytmu grupowania przestrzennego opartego na gęstości dla zastosowań z szumem (DBSCAN). Algorytm wymaga dwóch parametrów: minimalnego rozmiaru skupienia (“minPts”) oraz maksymalnej dopuszcza… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmdbscanclustering.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmdbscanclustering.cpp#L84) |
