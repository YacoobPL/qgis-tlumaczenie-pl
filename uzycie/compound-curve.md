# compound curve → krzywa złożona (CompoundCurve)

Status: **do potwierdzenia**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **2** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bcompound[\s\-]*curve(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| CompoundCurve | Krzywa złożona (CompoundCurve) | kod programu (bez przypisanej klasy) | [qgswkbtypes.cpp](https://github.com/qgis/QGIS/blob/master/src/core/geometry/qgswkbtypes.cpp#L237) |
| This algorithm takes a lines layer and creates a new one in which each line is replaced by a set of lines representing the segments in the original line. Each line in the resulting layer contains only a start and an end point, with no intermediate nodes betwee… | Algorytm tworzy z warstwy liniowej nową warstwę liniową, w której każda linia jest zastępowana przez zestaw linii reprezentujących odcinki w pierwotnej linii. Każda linia w wyjściowej warstwie zawiera tylko punkt początkowy i końcowy, bez pośrednich węzłów mię… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmexplode.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmexplode.cpp#L59) |
