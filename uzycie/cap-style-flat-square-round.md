# cap style (flat / square / round) → styl zakończenia: płaski / kwadratowy / zaokrąglony

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **13** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bcap[\s\-]*style(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Cap style | Styl zakończenia | panel `QgsOffsetUserInputBase` | [qgsoffsetuserinputwidget.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoffsetuserinputwidget.ui) |
| Cap style | Styl zakończenia | panel `WidgetEllipseBase` | [widget_ellipse.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/widget_ellipse.ui) |
| Cap style | Styl zakończenia | panel `WidgetFilledLine` | [widget_filledline.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/widget_filledline.ui) |
| Cap style (×2) | Styl zakończenia | okno „Raster Line Symbol” | [widget_gradientline.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/widget_gradientline.ui) |
| Cap style | Styl zakończenia | panel `WidgetSimpleLine` | [widget_simpleline.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/widget_simpleline.ui) |
| Cap style | Styl zakończenia | panel `WidgetSimpleMarker` | [widget_simplemarker.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/widget_simplemarker.ui) |
| End cap style | Styl zakończenia | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmbuffer.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmbuffer.cpp#L67) |
| End cap style | Styl zakończenia | okno „Opcje” → grupa „Narzędzie przesunięcia krzywej” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| End cap style | Styl zakończenia | kod: klasa `VariableDistanceBuffer` | — |
| Line cap style | Styl zakończenia linii | kod programu (bez przypisanej klasy) | [qgssymbollayer.cpp](https://github.com/qgis/QGIS/blob/master/src/core/symbology/qgssymbollayer.cpp#L108) |
| end cap style for buffer. Valid values are 'round', 'flat' or 'square' | styl zakończenia bufora. Prawidłowe wartości to 'round', 'flat' lub 'square' | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| This algorithm computes a buffer area for all the features in an input layer, using a fixed or dynamic distance. The segments parameter controls the number of line segments to use to approximate a quarter circle when creating rounded offsets. The end cap style… | Algorytm oblicza obszar bufora dla wszystkich obiektów warstwy wejściowej wykorzystując stałą lub zmienna szerokość bufora. Parametr liczby odcinków określa stopień zaokrąglenia załamań bufora. Parametr stylu zakończenia określa jak będą traktowane zakończenia… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmbuffer.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmbuffer.cpp#L84) |
