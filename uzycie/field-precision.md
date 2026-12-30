# field precision → precyzja pola (liczba miejsc dziesiętnych)

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 25 tekstów do poprawy).

Tekstów QGIS zawierających termin: **6** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bfield[\s\-]*precision(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Field precision | Liczba cyfr | kod: klasa `FieldsPyculator` | — |
| Field precision | Liczba cyfr | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmaddtablefield.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmaddtablefield.cpp#L117) |
| Result field precision | Dokładność pola wynikowego | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmfieldcalculator.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmfieldcalculator.cpp#L107) |
| Maximum number of digits after the decimal place. For example 123.45 requires a field precision of 2. | Maksymalna liczba cyfr po przecinku. Np. 123.45 wymaga dokładności pola równej 2. | okno „Dodaj pole” | [qgsaddattrdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsaddattrdialogbase.ui) |
| Maximum number of digits after the decimal place. For example 123.45 requires a field precision of 2. | Maksymalna liczba cyfr po przecinku. Np. 123.45 wymaga dokładności pola równej 2. | okno „Kalkulator pól” → grupa „Twórz nowe pole” | [qgsfieldcalculatorbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsfieldcalculatorbase.ui) |
| %1 field in layer %2 has different field precision than the destination layer (%3 vs %4). %1 field precision will be extended to match the larger of the two. | Pole %1 w warstwie %2 ma inną dokładność niż pole w warstwie docelowej (%3 i %4). Dokładność pola %1 zostanie zwiększona do większej z tych dwóch wartości. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmmergevector.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmmergevector.cpp#L212) |
