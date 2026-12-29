# dissolve → Agreguj (algorytm); agregacja (operacja)

Status: **do dyskusji**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **31** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bdissolve(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Dissolve | Agreguj | kod: klasa `Dissolve` | — |
| Dissolve | Agreguj | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmdissolve.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmdissolve.cpp#L245) |
| Dissolved | Agreguj | kod: klasa `Dissolve` | — |
| Dissolved | Agreguj | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Dissolved | Zagregowane obiekty | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmcoverageunion.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmcoverageunion.cpp#L58) |
| Dissolve field | Pole agregacji | kod: klasa `Dissolve` | — |
| Dissolve result | Agreguj wyniki | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmbuffer.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmbuffer.cpp#L72) |
| Dissolve result | Agreguj wyniki | kod: klasa `VariableDistanceBuffer` | — |
| Dissolve coverage | Agreguj pokrycie | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmcoverageunion.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmcoverageunion.cpp#L37) |
| Dissolve field(s) | Agreguj pola | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmdissolve.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmdissolve.cpp#L267) |
| Dissolve all results | Agreguj wszystkie wyniki | kod: klasa `Buffer` | — |
| Dissolve all results | Agreguj wszystkie wyniki | kod: klasa `OneSideBuffer` | — |
| Dissolve by attribute | Agreguj według pola | kod: klasa `Buffer` | — |
| Dissolve by attribute | Agreguj wg pola | kod: klasa `OneSideBuffer` | — |
| Count dissolved features | Zlicz zagregowane obiekty | kod: klasa `Dissolve` | — |
| Dissolve common boundaries | Agreguj wspólne granice | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| dissolve,union,combine,collect | dissolve,union,combine,collect | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmdissolve.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmdissolve.cpp#L250) |
| union,dissolve,point,represents,set | union,dissolve,point,represents,set | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Failed to dissolve Delaunay triangles. | Nie udało się wykonać agregacji trójkątów Delone. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmconcavehull.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmconcavehull.cpp#L302) |
| Dissolves a coverage of polygon features. | Scala pokrycie złożone z obiektów poligonowych. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmcoverageunion.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmcoverageunion.cpp#L63) |
| There are no features in the dissolved layer. | Warstwa po agregacji nie zawiera obiektów. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmconcavehull.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmconcavehull.cpp#L306) |
| No geometry was returned for dissolved coverage | Nie zwrócono geometrii dla zagregowanego pokrycia | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmcoverageunion.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmcoverageunion.cpp#L156) |
| Compute area and perimeter of dissolved features | Oblicz pole powierzchni i obwód zagregowanych obiektów | kod: klasa `Dissolve` | — |
| Name of column used to dissolve common boundaries | Nazwa kolumny używanej do agregacji przez usuwanie wspólnych granic | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Failed to compute concave hull: Dissolve algorithm not found! | Obliczenie otoczki wklęsłej nie powiodło się: nie znaleziono algorytmu Agreguj! | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmconcavehull.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmconcavehull.cpp#L295) |
| attributes,sum,mean,median,count,collect,dissolve,statistics,merge,combine,concatenate | atrybuty,suma,średnia,mediana,zlicz,zbierz,agreguj,statystyki,złączenie,łącz,złącz | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmaggregate.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmaggregate.cpp#L62) |
| Dissolves boundaries between adjacent areas sharing a common category number or attribute | Scal granice przyległych poligonów posiadające tę samą kategorię lub atrybut | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Dissolves boundaries between adjacent areas sharing a common category number or attribute. | Agreguje granice między sąsiednimi obszarami o wspólnym numerze kategorii lub wspólnej wartości atrybutu. | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| All output geometries will be converted to multi geometries, even those with just a single part. This algorithm does not dissolve overlapping geometries - they will be collected together without modifying the shape of each geometry part. | Wszystkie geometrie warstwy wynikowej zostaną przekonwertowane do wieloczęściowych, również te powstałe tylko z jednej części. Algorytm nie agreguje nachodzących na siebie geometrii - zostaną one zgrupowane bez modyfikowania kształtu którejkolwiek z nich. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmdissolve.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmdissolve.cpp#L403) |
| This algorithm operates on a coverage (represented as a set of polygon features with exactly matching edge geometry) to dissolve (union) the geometries. It provides a heavily optimized approach for unioning these features compared with the standard Dissolve to… | Algorytm operuje na pokryciu (reprezentowanym jako zestaw poligonowych obiektów z dokładnie dopasowaną geometrią krawędzi) w celu zagregowania (suma) geometrii. Zapewnia on wysoce zoptymalizowane podejście do łączenia tych obiektów w porównaniu ze standardowym… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmcoverageunion.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmcoverageunion.cpp#L68) |
| This algorithm takes a vector layer and combines their features into new features. One or more attributes can be specified to dissolve features belonging to the same class (having the same value for the specified attributes), alternatively all features can be… | Algorytm łączy obiekty warstwy wektorowej w nowe obiekty. Możliwe jest określenie jednego lub więcej atrybutów do złączenia obiektów należących do tej samej klasy (posiadających te same wartości dla określonych atrybutów), alternatywnie wszystkie obiekty mogą… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmdissolve.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmdissolve.cpp#L278) |
