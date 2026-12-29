# hub / hub lines / join by lines (hub lines) → Połącz liniami (linie gwiaździste); hub → punkt docelowy (centrum), spoke → punkt źródłowy (szprycha)

Status: **do dyskusji**, pewność: niska. Rozbieżność z obecnym tłumaczeniem: tak (szac. 12 tekstów do poprawy).

Tekstów QGIS zawierających termin: **25** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bhub(?:s|es|ed|d|ing)?\b|\bhub[\s\-]*lines(?:s|es|ed|d|ing)?\b|\bjoin[\s\-]*by[\s\-]*lines(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Hub layer | Warstwa huba | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmjoinwithlines.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmjoinwithlines.cpp#L57) |
| Hub lines | Linie hubów | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmhubdistance.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmhubdistance.cpp#L89) |
| Hub points | Punkty hubów | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmhubdistance.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmhubdistance.cpp#L90) |
| Hub distance | Odległość huba | kod: klasa `HubDistanceLines` | — |
| Hub distance | Odległość huba | kod: klasa `HubDistancePoints` | — |
| Hub ID field | Pole ID huba | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmjoinwithlines.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmjoinwithlines.cpp#L58) |
| Destination hubs layer | Warstwa hubów (obiekty docelowe) | kod: klasa `HubDistanceLines` | — |
| Destination hubs layer | Warstwa hubów (obiekty docelowe) | kod: klasa `HubDistancePoints` | — |
| Distance to nearest hub | Odległość do najbliższego huba | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmhubdistance.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmhubdistance.cpp#L36) |
| Destination layer (hubs) | Warstwa docelowa (huby) | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmhubdistance.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmhubdistance.cpp#L84) |
| Hub layer name attribute | Pole atrybutu obiektu warstwy hubów | kod: klasa `HubDistanceLines` | — |
| Hub layer name attribute | Pole atrybutu obiektu warstwy hubów | kod: klasa `HubDistancePoints` | — |
| Hub layer name attribute | Atrybut nazwy w warstwie hubów | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmhubdistance.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmhubdistance.cpp#L85) |
| Join by lines (hub lines) | Połącz liniami (linie huba) | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmjoinwithlines.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmjoinwithlines.cpp#L37) |
| lines,points,hub,spoke,distance | lines,points,hub,spoke,distance | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmhubdistance.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmhubdistance.cpp#L41) |
| Distance to nearest hub (points) | Odległość do najbliższego huba (punkty) | kod: klasa `HubDistancePoints` | — |
| Distance to nearest hub (line to hub) | Odległość do najbliższego huba (linia do huba) | kod: klasa `HubDistanceLines` | — |
| Same layer given for both hubs and spokes | Ta sama warstwa wybrana dla hubów i szprych | kod: klasa `HubDistanceLines` | — |
| Same layer given for both hubs and spokes | Ta sama warstwa wybrana dla hubów i szprych | kod: klasa `HubDistancePoints` | — |
| Same layer given for both hubs and spokes | Ta sama warstwa wybrana dla hub-ów i źródeł | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmjoinwithlines.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmjoinwithlines.cpp#L121) |
| Feature %1 does not have any neighbour hubs. | Obiekt %1 nie ma żadnych sąsiednich hubów. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmhubdistance.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmhubdistance.cpp#L213) |
| Hub layer fields to copy (leave empty to copy all fields) | Pola warstwy huba do skopiowania (zostaw puste, aby skopiować wszystkie pola) | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmjoinwithlines.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmjoinwithlines.cpp#L61) |
| join,connect,lines,points,hub,spoke,geodesic,great,circle | join,connect,lines,points,hub,spoke,geodesic,great,circle | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmjoinwithlines.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmjoinwithlines.cpp#L42) |
| The same layer was specified for both the hubs and spokes. The hubs and spoke layers must be different layers. | Wskazano tę samą warstwę dla hubów i szprych. Warstwa hubów i warstwa szprych muszą być różnymi warstwami. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmhubdistance.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmhubdistance.cpp#L98) |
| This algorithm creates hub and spoke diagrams by connecting lines from points on the Spoke layer to matching points in the Hub layer. Determination of which hub goes with each point is based on a match between the Hub ID field on the hub points and the Spoke I… | Algorytm ten tworzy diagramy piasty-szprych, łącząc linie z punktów w warstwie Szprychy do pasujących punktów w warstwie Hub. Określenie, która piasta pasuje do danego punktu, opiera się na dopasowaniu pola "Pole ID huba" w punktach huba i pola "Pole ID szpryc… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmjoinwithlines.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmjoinwithlines.cpp#L90) |
