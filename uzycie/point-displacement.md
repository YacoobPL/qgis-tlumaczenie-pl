# point displacement → Rozsunięcie punktów

Status: **do dyskusji**, pewność: niska. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **2** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bpoint[\s\-]*displacement(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Point Displacement | Rozsunięcie punktów | kod programu (bez przypisanej klasy) | [qgsrendererregistry.cpp](https://github.com/qgis/QGIS/blob/master/src/core/symbology/qgsrendererregistry.cpp#L50) |
| The point displacement renderer only applies to (single) point layers. '%1' is not a (single) point layer and cannot be displayed by the point displacement renderer. | Renderowanie rozsuniętych punktów jest możliwe tylko dla warstw typu (single) POINT. '%1' nie jest warstwą typu (single) POINT i nie może być wyświetlana jako rozsunięte punkty. | kod: klasa `QgsPointDisplacementRendererWidget` | [qgspointdisplacementrendererwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/symbology/qgspointdisplacementrendererwidget.cpp#L442) |
