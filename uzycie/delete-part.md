# delete part → Usuń część

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **3** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bdelete[\s\-]*part(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Delete Part | Usuń część | Okno główne QGIS → menu „Edycja” → „Edytuj geometrię” (także pasek narzędzi „Zaawansowana digitalizacja”) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Delete part | Usuń część | kod: klasa `QgsMapToolDeletePart` | [qgsmaptooldeletepart.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsmaptooldeletepart.cpp#L49) |
| If there are selected features, the delete parts tool only applies to those. Clear the selection and try again. | Jeśli są zaznaczone obiekty, narzędzie usuwania części działa tylko na nich. Wyczyść zaznaczenie i spróbuj ponownie. | kod: klasa `QgsMapToolDeletePart` | [qgsmaptooldeletepart.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsmaptooldeletepart.cpp#L98) |
