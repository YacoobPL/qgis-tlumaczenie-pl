# frame rate → liczba klatek na sekundę

Status: **do potwierdzenia**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 3 tekstów do poprawy).

Tekstów QGIS zawierających termin: **4** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bframe[\s\-]*rate(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Frame rate | Liczba klatek | okno „Ustawienia animacji” → grupa „Symbol jest animowany” | [qgssymbolanimationsettingswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/qgssymbolanimationsettingswidgetbase.ui) |
| Frame rate | Liczba klatek | panel `WidgetAnimatedMarker` | [widget_animatedmarker.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/widget_animatedmarker.ui) |
| Frame rate (frames per second) | Liczba klatek (na sekundę) | panel `QgsTemporalMapSettingsWidgetBase` | [qgstemporalmapsettingswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgstemporalmapsettingswidgetbase.ui) |
| The symbol will be animated using the specified frame rate. The @symbol_frame variable can be used in symbol property expressions in order to dynamically alter the symbol's appearance over time. | Symbol będzie animowany z zastosowaniem określonej liczby klatek na sekundę. Zmienna @symbol_frame może być używana w wyrażeniach właściwości symbolu w celu dynamicznej zmiany wyglądu symbolu w czasie. | okno „Ustawienia animacji” → grupa „Symbol jest animowany” | [qgssymbolanimationsettingswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/qgssymbolanimationsettingswidgetbase.ui) |
