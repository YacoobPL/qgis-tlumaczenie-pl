# conditional formatting / conditional styling → formatowanie warunkowe; style warunkowe

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **4** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bconditional[\s\-]*formatting(?:s|es|ed|d|ing)?\b|\bconditional[\s\-]*styling(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Conditional formatting | Formatowanie warunkowe | okno „Tabela atrybutów” | [qgsattributetabledialog.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsattributetabledialog.ui) |
| Toggle Table Conditional Styling | Przełącz stylizację warunkową tabeli | okno „Tabela atrybutów” (tekst ustawiany w kodzie) | [qgslayoutattributetablewidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/layout/qgslayoutattributetablewidget.cpp#L950) |
| Apply layer conditional styling rules | Zastosuj warunkowe reguły stylizacji warstwy | okno „Tabela atrybutów” → grupa „Wygląd” | [qgslayoutattributetablewidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/layout/qgslayoutattributetablewidgetbase.ui) |
| Attribute table settings: choice and order of columns and conditional styling | Ustawienia tabeli atrybutów: wybór i kolejność kolumn oraz stylizacja warunkowa | kod: klasa `QgsMapLayerStyleCategoriesModel` | [qgsmaplayerstylecategoriesmodel.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgsmaplayerstylecategoriesmodel.cpp#L328) |
