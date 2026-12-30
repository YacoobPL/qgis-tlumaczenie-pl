# curve polygon → poligon krzywoliniowy (CurvePolygon)

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. None tekstów do poprawy).

Tekstów QGIS zawierających termin: **2** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bcurve[\s\-]*polygon(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| CurvePolygon | Poligon zakrzywiony (CurvePolygon) | kod programu (bez przypisanej klasy) | [qgswkbtypes.cpp](https://github.com/qgis/QGIS/blob/master/src/core/geometry/qgswkbtypes.cpp#L239) |
| This algorithm creates wedge shaped buffers from input points. The azimuth parameter gives the angle (in degrees) for the middle of the wedge to point. The buffer width (in degrees) is specified by the width parameter. Note that the wedge will extend to half o… | Algorytm tworzy bufory w kształcie klina z podanych punktów. Parametr azymutu podaje kąt (w stopniach) dla środka klina względem punktu. Szerokość bufora (w stopniach) jest określona przez parametr szerokości. Należy zauważyć, że klin będzie rozciągał się do p… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmwedgebuffers.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmwedgebuffers.cpp#L73) |
