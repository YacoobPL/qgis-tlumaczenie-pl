# dash pattern / custom dash pattern → wzór kresek; własny wzór kresek

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 5 tekstów do poprawy).

Tekstów QGIS zawierających termin: **12** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bdash[\s\-]*pattern(?:s|es|ed|d|ing)?\b|\bcustom[\s\-]*dash[\s\-]*pattern(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Custom dash pattern | Własny styl linii | kod programu (bez przypisanej klasy) | [qgssymbollayer.cpp](https://github.com/qgis/QGIS/blob/master/src/core/symbology/qgssymbollayer.cpp#L107) |
| Custom Dash Pattern | Własny styl linii | kod: klasa `QgsDashSpaceDialog` | [qgsdashspacedialog.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/symbology/qgsdashspacedialog.cpp#L124) |
| Custom Dash Pattern | Własny styl linii | kod: klasa `QgsSimpleLineSymbolLayerWidget` | [qgssymbollayerwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/symbology/qgssymbollayerwidget.cpp#L540) |
| Dash pattern offset | Przesunięcie wzoru kreski | kod programu (bez przypisanej klasy) | [qgssymbollayer.cpp](https://github.com/qgis/QGIS/blob/master/src/core/symbology/qgssymbollayer.cpp#L139) |
| Use custom dash pattern | Własny styl linii | panel `WidgetSimpleLine` | [widget_simpleline.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/widget_simpleline.ui) |
| Align dash pattern to line length | Dopasuj wzór kresek do długości linii | panel `WidgetSimpleLine` | [widget_simpleline.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/widget_simpleline.ui) |
| Tweak dash pattern at sharp corners | Popraw wzór kreski na ostrych rogach | panel `WidgetSimpleLine` | [widget_simpleline.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/widget_simpleline.ui) |
| WARNING: Custom dash pattern required but not provided. Using default dash pattern. | OSTRZEŻENIE: Wymagany niestandardowy wzór kreskowania nie został podany. Używany jest domyślny wzór kreskowania. | kod programu (bez przypisanej klasy) | [qgssymbollayerutils.cpp](https://github.com/qgis/QGIS/blob/master/src/core/symbology/qgssymbollayerutils.cpp#L2481) |
| If enabled, the dash pattern for the line will be dynamically refined over sharp corners | Jeśli ta opcja jest włączona, wzór kresek dla linii będzie dynamicznie poprawiany na ostrych rogach | panel `WidgetSimpleLine` | [widget_simpleline.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/widget_simpleline.ui) |
| dash pattern, as an array of numbers representing dash and gap lengths. Must contain an even number of elements. | wzór kreskowania jako tablica liczb określających długości kresek i przerw. Musi zawierać parzystą liczbę elementów. | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| If enabled, the dash pattern sizes will be dynamically tweaked to ensure that the end of the line is represented by a complete dash element | Jeśli ta opcja jest włączona, rozmiary wzorów kresek będą dynamicznie modyfikowane, aby zapewnić, że koniec linii jest reprezentowany przez pełny element kreski | panel `WidgetSimpleLine` | [widget_simpleline.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/widget_simpleline.ui) |
| Applies a dash pattern to a geometry, returning a MultiLineString geometry which is the input geometry stroked along each line/ring with the specified pattern. | Stosuje wzór kreskowania do geometrii, zwracając geometrię typu wielolinia utworzoną przez wykreślenie każdej linii/pierścienia geometrii wejściowej zgodnie z podanym wzorem. | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
