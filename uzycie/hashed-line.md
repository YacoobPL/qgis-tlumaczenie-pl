# hashed line → linia kresek poprzecznych

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 1 tekstów do poprawy).

Tekstów QGIS zawierających termin: **4** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bhashed[\s\-]*line(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Hashed Line | linia hash | kod programu (bez przypisanej klasy) | [qgssymbollayerregistry.cpp](https://github.com/qgis/QGIS/blob/master/src/core/symbology/qgssymbollayerregistry.cpp#L38) |
| Add extra hash being displayed with the hashed line | Dodaj dodatkową kreskę wyświetlaną wraz z linią z kreskami | kod: klasa `QgsTemplatedLineSymbolLayerWidget` | [qgssymbollayerwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/symbology/qgssymbollayerwidget.cpp#L2493) |
| Create blank segments where hashed lines won't be displayed | Utwórz puste odcinki, na których linie z kreskami nie będą wyświetlane | kod: klasa `QgsTemplatedLineSymbolLayerWidget` | [qgssymbollayerwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/symbology/qgssymbollayerwidget.cpp#L2492) |
| Select and modify (move, rotate, delete) extra hashes being displayed with the hashed line | Zaznacz i modyfikuj (przesuń, obróć, usuń) dodatkowe kreski wyświetlane wraz z linią z kreskami | kod: klasa `QgsTemplatedLineSymbolLayerWidget` | [qgssymbollayerwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/symbology/qgssymbollayerwidget.cpp#L2494) |
