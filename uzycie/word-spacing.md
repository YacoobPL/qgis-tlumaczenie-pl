# word spacing → odstęp między wyrazami

Status: **do potwierdzenia**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 1 tekstów do poprawy).

Tekstów QGIS zawierających termin: **3** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bword[\s\-]*spacing(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Word spacing | Odstępy słów | kod programu (bez przypisanej klasy) | [qgspallabeling.cpp](https://github.com/qgis/QGIS/blob/master/src/core/labeling/qgspallabeling.cpp#L150) |
| Stretch Word Spacing | Rozciągnij odstępy między wyrazami | okno „Ustawienia etykietowania warstw” (tekst ustawiany w kodzie) | [qgstextformatwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgstextformatwidget.cpp#L387) |
| Stretches (or shrinks) word spacing so that the curved label fits the whole line. | Rozciąga (lub ścieśnia) odstępy między wyrazami, tak aby etykieta zakrzywiona zajmowała całą linię. | okno „Ustawienia etykietowania warstw” (tekst ustawiany w kodzie) | [qgstextformatwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgstextformatwidget.cpp#L2194) |
