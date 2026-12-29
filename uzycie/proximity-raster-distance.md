# proximity (raster distance) → Mapa odległości (raster odległości)

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 3 tekstów do poprawy).

Tekstów QGIS zawierających termin: **7** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bproximity(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Proximity map | Mapa sąsiedztwa | kod: klasa `proximity` | — |
| Proximity (raster distance) | Rastrowa mapa sąsiedztwa | kod: klasa `proximity` | — |
| distance,shortest,minimum,nearest,closest,proximity | distance,shortest,minimum,nearest,closest,proximity | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmshortestline.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmshortestline.cpp#L43) |
| Nodata value to use for the destination proximity raster | Wartość "brak danych" do użycia dla docelowego rastra sąsiedztwa | kod: klasa `proximity` | — |
| join,connect,attributes,values,fields,tables,proximity,closest,neighbour,neighbor,n-nearest,distance | join,connect,attributes,values,fields,tables,proximity,closest,neighbour,neighbor,n-nearest,distance | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmjoinbynearest.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmjoinbynearest.cpp#L44) |
| This algorithm creates a line layer as the shortest line between the source and the destination layer. By default only the first nearest feature of the destination layer is taken into account. The n-nearest neighboring features number can be specified. If a ma… | Algorytm tworzy warstwę liniową z najkrótszymi liniami między warstwą źródłową i docelową. Domyślnie przyjmowany jest tylko pierwszy najbliższy obiekt warstwy docelowej. Można określić liczbę n najbliższych sąsiednich obiektów. Jeśli określona zostanie maksyma… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmshortestline.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmshortestline.cpp#L63) |
| This algorithm takes an input vector layer and creates a new vector layer that is an extended version of the input one, with additional attributes in its attribute table. The additional attributes and their values are taken from a second vector layer, where fe… | Algorytm przetwarza wejściową warstwę wektorową w nową warstwę wektorową, będącą rozszerzoną o dodatkowe atrybuty pochodzące z warstwy wejściowej. Dodatkowe atrybuty i ich wartości są przyjmowane z drugiej warstwy wektorowej, w której obiekty są łączone poprze… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmjoinbynearest.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmjoinbynearest.cpp#L88) |
