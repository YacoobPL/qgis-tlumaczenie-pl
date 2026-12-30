# empty geometry → pusta geometria (empty)

Status: **do dyskusji**, pewność: niska. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **5** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bempty[\s\-]*geometry(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| empty geometry | pusta geometria | Kreator wyrażeń (lista funkcji i ich pomoc) | [qgsexpression.cpp](https://github.com/qgis/QGIS/blob/master/src/core/expression/qgsexpression.cpp#L1102) |
| An empty geometry | Pusta geometria | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Returns a valid geometry or an empty geometry if the geometry could not be made valid. | Zwraca poprawną geometrię lub pustą geometrię, jeśli nie udało się jej naprawić. | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| This algorithm creates a point layer, with points placed randomly in the polygons of the Input polygon layer . For each feature in the Input polygon layer , the algorithm attempts to add the specified Number of points for each feature to the output layer. A Mi… | Algorytm tworzy warstwę punktową, z punktami umieszczonymi losowo w poligonach wejściowej warstwy poligonowej . Dla każdego obiektu w wejściowej warstwie poligonowej , algorytm próbuje dodać określoną liczbę punktów dla każdego obiektu do warstwy wyjściowej. M… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmrandompointsinpolygons.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmrandompointsinpolygons.cpp#L108) |
| This algorithm creates a point layer with points placed randomly on the lines of the Input line layer . The default behavior is that the generated point features inherit the attributes of the line feature on which they were generated. Parameters / options: For… | Algorytm tworzy warstwę punktową, z punktami umieszczonymi losowo na liniach wejściowej warstwy liniowej . Domyślnie wygenerowane elementy punktowe dziedziczą atrybuty obiektu liniowego, na którym zostały wygenerowane. . Parametery / ustawienia: Dla każdego ob… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmrandompointsonlines.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmrandompointsonlines.cpp#L103) |
