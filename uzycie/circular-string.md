# circular string → łuk kołowy (CircularString)

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. None tekstów do poprawy).

Tekstów QGIS zawierających termin: **8** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bcircular[\s\-]*string(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| CircularString | Krzywa (CircularString) | kod programu (bez przypisanej klasy) | [qgswkbtypes.cpp](https://github.com/qgis/QGIS/blob/master/src/core/geometry/qgswkbtypes.cpp#L233) |
| Circular string by radius | Ciąg łuków według promienia | kod programu (bez przypisanej klasy) | [qgsmaptoolshapecircularstringradius.cpp](https://github.com/qgis/QGIS/blob/master/src/app/maptools/qgsmaptoolshapecircularstringradius.cpp#L48) |
| Input curve (circularstring, linestring) | Krzywa wejściowa (circularstring, linestring) | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Could not create circular string from %2 [%1] | Nie udało się utworzyć ciągu łuków kołowych z %2 [%1] | kod: klasa `QgsDwgImporter` | [qgsdwgimporter.cpp](https://github.com/qgis/QGIS/blob/master/src/app/dwg/qgsdwgimporter.cpp#L1539) |
| CircularString has less than 3 points and is not empty. | Geometria CircularString ma mniej niż 3 punkty i nie jest pusta. | kod programu (bez przypisanej klasy) | [qgscircularstring.cpp](https://github.com/qgis/QGIS/blob/master/src/core/geometry/qgscircularstring.cpp#L379) |
| distance,curve,circularstring,first,last,direct,euclidean,linestring,vertex | distance,curve,circularstring,first,last,direct,euclidean,linestring,vertex | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Returns the direct/euclidean distance between the first and last vertex of a geometry. The geometry must be a curve (circularstring, linestring). | Zwraca odległość w linii prostej (euklidesową) między pierwszym a ostatnim wierzchołkiem geometrii. Geometria musi być krzywą (ciągiem łuków kołowych, linią). | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| This algorithm takes a lines layer and creates a new one in which each line is replaced by a set of lines representing the segments in the original line. Each line in the resulting layer contains only a start and an end point, with no intermediate nodes betwee… | Algorytm tworzy z warstwy liniowej nową warstwę liniową, w której każda linia jest zastępowana przez zestaw linii reprezentujących odcinki w pierwotnej linii. Każda linia w wyjściowej warstwie zawiera tylko punkt początkowy i końcowy, bez pośrednich węzłów mię… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmexplode.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmexplode.cpp#L59) |
