# stroke style / pen style → styl obrysu (wartości: linia ciągła, linia kreskowa, linia kropkowa, linia kreska-kropka, linia kreska-kropka-kropka, bez linii)

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **6** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bstroke[\s\-]*style(?:s|es|ed|d|ing)?\b|\bpen[\s\-]*style(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Stroke style | Styl obrysu | panel `WidgetEllipseBase` | [widget_ellipse.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/widget_ellipse.ui) |
| Stroke style | Styl obrysu | panel `WidgetSimpleFill` | [widget_simplefill.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/widget_simplefill.ui) |
| Stroke style | Styl obrysu | panel `WidgetSimpleLine` | [widget_simpleline.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/widget_simpleline.ui) |
| Stroke style | Styl obrysu | panel `WidgetSimpleMarker` | [widget_simplemarker.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/widget_simplemarker.ui) |
| Symbol stroke style | Styl obrysu symbolu | kod programu (bez przypisanej klasy) | [qgssymbollayer.cpp](https://github.com/qgis/QGIS/blob/master/src/core/symbology/qgssymbollayer.cpp#L59) |
| Pen style '%1' is not supported for SLD | Styl pióra '%1' nie jest obsługiwany dla SLD | kod programu (bez przypisanej klasy) | [qgssymbollayerutils.cpp](https://github.com/qgis/QGIS/blob/master/src/core/symbology/qgssymbollayerutils.cpp#L2522) |
