# spoke → punkt źródłowy (szprycha)

Status: **do dyskusji**, pewność: niska. Rozbieżność z obecnym tłumaczeniem: tak (szac. None tekstów do poprawy).

Tekstów QGIS zawierających termin: **11** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bspoke(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Spoke layer | Szprychy | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmjoinwithlines.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmjoinwithlines.cpp#L64) |
| Spoke ID field | Pole ID szprychy | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmjoinwithlines.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmjoinwithlines.cpp#L65) |
| Source layer (spokes) | Warstwa źródłowa (szprychy) | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmhubdistance.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmhubdistance.cpp#L83) |
| lines,points,hub,spoke,distance | lines,points,hub,spoke,distance | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmhubdistance.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmhubdistance.cpp#L41) |
| Same layer given for both hubs and spokes | Ta sama warstwa wybrana dla hubów i szprych | kod: klasa `HubDistanceLines` | — |
| Same layer given for both hubs and spokes | Ta sama warstwa wybrana dla hubów i szprych | kod: klasa `HubDistancePoints` | — |
| Same layer given for both hubs and spokes | Ta sama warstwa wybrana dla hub-ów i źródeł | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmjoinwithlines.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmjoinwithlines.cpp#L121) |
| join,connect,lines,points,hub,spoke,geodesic,great,circle | join,connect,lines,points,hub,spoke,geodesic,great,circle | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmjoinwithlines.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmjoinwithlines.cpp#L42) |
| Spoke layer fields to copy (leave empty to copy all fields) | Pola warstwy szprych do skopiowania (zostaw puste, aby skopiować wszystkie pola) | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmjoinwithlines.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmjoinwithlines.cpp#L68) |
| The same layer was specified for both the hubs and spokes. The hubs and spoke layers must be different layers. | Wskazano tę samą warstwę dla hubów i szprych. Warstwa hubów i warstwa szprych muszą być różnymi warstwami. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmhubdistance.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmhubdistance.cpp#L98) |
| This algorithm creates hub and spoke diagrams by connecting lines from points on the Spoke layer to matching points in the Hub layer. Determination of which hub goes with each point is based on a match between the Hub ID field on the hub points and the Spoke I… | Algorytm ten tworzy diagramy piasty-szprych, łącząc linie z punktów w warstwie Szprychy do pasujących punktów w warstwie Hub. Określenie, która piasta pasuje do danego punktu, opiera się na dopasowaniu pola "Pole ID huba" w punktach huba i pola "Pole ID szpryc… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmjoinwithlines.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmjoinwithlines.cpp#L90) |
