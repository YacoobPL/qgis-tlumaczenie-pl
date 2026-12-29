# geographic CRS → geograficzny układ współrzędnych

Status: **do potwierdzenia**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **1** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bgeographic[\s\-]*CRS(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| In case of no other information to evaluate the map unit sized symbols, it uses default scale (on projected CRS) or default map units per mm (on geographic CRS). | W przypadku braku innych informacji do oceny wielkości symboli w jednostkach mapy, używa domyślnej skali (w układzie współrzędnych płaskich) lub domyślnych jednostek mapy na mm (w układzie współrzędnych geograficznych). | okno „Właściwości projektu” (tekst ustawiany w kodzie) | [qgsprojectproperties.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsprojectproperties.cpp#L782) |
