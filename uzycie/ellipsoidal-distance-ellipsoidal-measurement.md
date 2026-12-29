# ellipsoidal distance / ellipsoidal measurement → odległość elipsoidalna (na elipsoidzie)

Status: **do potwierdzenia**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **3** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bellipsoidal[\s\-]*distance(?:s|es|ed|d|ing)?\b|\bellipsoidal[\s\-]*measurement(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Show Ellipsoidal Distances | Pokaż odległości elipsoidalne | okno „Opcje” (tekst ustawiany w kodzie) | [qgsoptions.cpp](https://github.com/qgis/QGIS/blob/master/src/app/options/qgsoptions.cpp#L1131) |
| If checked, the algorithm will bypass the spatial index and calculate ellipsoidal distances for all point combinations. This will reduce performance but provide accurate results. | Po zaznaczeniu tej opcji algorytm pominie indeks przestrzenny i obliczy odległości elipsoidalne dla wszystkich kombinacji punktów. Zmniejszy to wydajność, ale zapewni dokładne wyniki. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmdistancematrix.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmdistancematrix.cpp#L119) |
| This algorithm creates a table containing a distance matrix, with distances between all the points in a points layer. The algorithm supports both Cartesian and ellipsoidal distance calculations. Cartesian calculations are performed using a spatial index and of… | Algorytm tworzy tabelę zawierającą macierz odległości między wszystkimi punktami warstwy punktowej. Algorytm obsługuje zarówno kartezjańskie, jak i elipsoidalne obliczenia odległości. Obliczenia kartezjańskie są wykonywane z użyciem indeksu przestrzennego i za… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmdistancematrix.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmdistancematrix.cpp#L56) |
