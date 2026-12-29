# curved geometry / curve polygon → geometria krzywoliniowa; poligon krzywoliniowy (CurvePolygon)

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 22 tekstów do poprawy).

Tekstów QGIS zawierających termin: **5** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bcurved[\s\-]*geometry(?:s|es|ed|d|ing)?\b|\bcurve[\s\-]*polygon(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| CurvePolygon | Poligon zakrzywiony (CurvePolygon) | kod programu (bez przypisanej klasy) | [qgswkbtypes.cpp](https://github.com/qgis/QGIS/blob/master/src/core/geometry/qgswkbtypes.cpp#L239) |
| Converts a geometry into its curved geometry equivalent. | Przekształca geometrię w jej krzywoliniowy odpowiednik. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmconverttocurves.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmconverttocurves.cpp#L66) |
| This algorithm converts a geometry into its curved geometry equivalent. Already curved geometries will be retained without change. | Algorytm przekształca geometrię w jej odpowiednik zakrzywionej geometrii. Już zakrzywione geometrie zostaną zachowane bez zmian. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmconverttocurves.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmconverttocurves.cpp#L58) |
| This specifies the maximum deviation allowed between the original location of vertices and where they would fall on the candidate curved geometry for a series of points to be converted to a curve. | Określa maksymalne dopuszczalne odchylenie między pierwotnym położeniem wierzchołków a miejscem, w którym padłyby one na kandydującą krzywą dla szeregu punktów, które mają zostać przekształcone w krzywą. | okno „Opcje” → grupa „Śledzenie” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| This algorithm creates wedge shaped buffers from input points. The azimuth parameter gives the angle (in degrees) for the middle of the wedge to point. The buffer width (in degrees) is specified by the width parameter. Note that the wedge will extend to half o… | Algorytm tworzy bufory w kształcie klina z podanych punktów. Parametr azymutu podaje kąt (w stopniach) dla środka klina względem punktu. Szerokość bufora (w stopniach) jest określona przez parametr szerokości. Należy zauważyć, że klin będzie rozciągał się do p… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmwedgebuffers.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmwedgebuffers.cpp#L73) |
