# regular polygon → wielokąt foremny

Status: **do potwierdzenia**, pewność: wysoka. Rozbieżność z obecnym tłumaczeniem: tak (szac. 8 tekstów do poprawy).

Tekstów QGIS zawierających termin: **8** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bregular[\s\-]*polygon(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Creates a regular polygon. | Tworzy poligon foremny. | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| center of the regular polygon | centrum poligonu foremnego | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Regular polygon from 2 points | Poligon foremny z 2 punktów | kod programu (bez przypisanej klasy) | [qgsmaptoolshaperegularpolygon2points.cpp](https://github.com/qgis/QGIS/blob/master/src/app/maptools/qgsmaptoolshaperegularpolygon2points.cpp#L40) |
| Regular polygon from center and a point | Poligon foremny ze środka i punktu | kod programu (bez przypisanej klasy) | [qgsmaptoolshaperegularpolygoncenterpoint.cpp](https://github.com/qgis/QGIS/blob/master/src/app/maptools/qgsmaptoolshaperegularpolygoncenterpoint.cpp#L40) |
| Regular polygon from center and a corner | Poligon foremny ze środka i narożnika | kod programu (bez przypisanej klasy) | [qgsmaptoolshaperegularpolygoncentercorner.cpp](https://github.com/qgis/QGIS/blob/master/src/app/maptools/qgsmaptoolshaperegularpolygoncentercorner.cpp#L40) |
| Number of sides/edges of the regular polygon | liczba boków/krawędzi poligonu foremnego | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Optional argument to construct the regular polygon. By default this value is 0. Value can be 0 (inscribed) or 1 (circumscribed). | Opcjonalny argument określający sposób konstruowania poligonu foremnego. Domyślnie ma wartość 0. Możliwe wartości to 0 (wpisany) lub 1 (opisany). | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| second point. The first if the regular polygon is inscribed. The midpoint of the first side if the regular polygon is circumscribed. | drugi punkt; początkowy, jeśli poligon foremny jest wpisany; środek pierwszego boku, jeśli poligon foremny jest opisany | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
