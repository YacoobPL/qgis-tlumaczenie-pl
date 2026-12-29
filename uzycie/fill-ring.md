# fill ring → Wypełnij pierścień

Status: **do potwierdzenia**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **3** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bfill[\s\-]*ring(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Fill Ring | Wypełnij pierścień | Okno główne QGIS → menu „Edycja” → „Edytuj geometrię” (także pasek narzędzi „Zaawansowana digitalizacja”) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Fill ring | Wypełnij pierścień | kod: klasa `QgsMapToolFillRing` | [qgsmaptoolfillring.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsmaptoolfillring.cpp#L38) |
| Fill Ring Creates a hole in a polygon and fills it with a new feature: Click+click to draw a new inner ring in a polygon and right click to finish and fill ring. Shift+click on existing inner ring to fill. | Wypełnij pierścień Tworzy otwór w poligonie i wypełnia go nowym obiektem: Klikaj kolejno, aby narysować nowy pierścień wewnętrzny w poligonie, a następnie kliknij prawym przyciskiem myszy, aby zakończyć i wypełnić pierścień. Shift+kliknięcie istniejącego pierś… | Okno główne QGIS → menu „Edycja” → „Edytuj geometrię” (także pasek narzędzi „Zaawansowana digitalizacja”) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
