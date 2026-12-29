# word wrap / wrap text → zawijanie tekstu (wierszy); wrap on character = zawijaj przy znaku

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **8** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bword[\s\-]*wrap(?:s|es|ed|d|ing)?\b|\bwrap[\s\-]*text(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| wordwrap | wordwrap | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Wrap Text (×2) | zawiń | okno „Tabela atrybutów” (tekst ustawiany w kodzie) | [qgslayoutattributetablewidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/layout/qgslayoutattributetablewidget.cpp#L99) |
| Wrap text on | Zawijaj tekst na | okno „Tabela atrybutów” → grupa „Wygląd” | [qgslayoutattributetablewidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/layout/qgslayoutattributetablewidgetbase.ui) |
| Wrap text on | Zawijaj tekst na | okno „Opcje legendy” → grupa „Zawijanie tekstu” | [qgslayoutlegendwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/layout/qgslayoutlegendwidgetbase.ui) |
| Automatic word wrap line length | Długość linii dla automatycznego zawijania słów | kod programu (bez przypisanej klasy) | [qgspallabeling.cpp](https://github.com/qgis/QGIS/blob/master/src/core/labeling/qgspallabeling.cpp#L154) |
| wordwrap('UNIVERSITY OF QGIS',-3) | wordwrap('UNIWERSYTET QGIS',-3) | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| wordwrap('UNIVERSITY OF QGIS',13) | wordwrap('UNIWERSYTET QGIS',11) | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
