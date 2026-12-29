# geoid / geoidal separation (undulation) → geoida; undulacja geoidy (odstęp geoidy od elipsoidy)

Status: **do potwierdzenia**, pewność: wysoka. Rozbieżność z obecnym tłumaczeniem: tak (szac. 1 tekstów do poprawy).

Tekstów QGIS zawierających termin: **6** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bgeoid(?:s|es|ed|d|ing)?\b|\bgeoidal[\s\-]*separation(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Altitude (geoid) | Wysokość względem geoidy | okno „Połączenie GPS” | [qgsgpsinformationwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsgpsinformationwidgetbase.ui) |
| Altitude (Geoid) | wysokość względem geoidy | okno „Ustawienia odbiorników GPS” (tekst ustawiany w kodzie) | [qgsgpsoptions.cpp](https://github.com/qgis/QGIS/blob/master/src/app/options/qgsgpsoptions.cpp#L145) |
| Geoidal separation | Undulacja | okno „Połączenie GPS” | [qgsgpsinformationwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsgpsinformationwidgetbase.ui) |
| Show Altitude (Geoid) | Pokaż wysokość względem geoidy | kod: klasa `QgsGpsToolBar` | [qgsgpstoolbar.cpp](https://github.com/qgis/QGIS/blob/master/src/app/gps/qgsgpstoolbar.cpp#L470) |
| Antenna altitude with respect to geoid (mean sea level) | Wysokość anteny odniesiona do geoidy (średniego poziomu morza) | okno „Połączenie GPS” | [qgsgpsinformationwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsgpsinformationwidgetbase.ui) |
| Difference between WGS-84 earth ellipsoid and mean sea level. -=geoid is below WGS-84 ellipsoid | Różnica między elipsoidą WGS-84 a średnim poziomem morza. -=geoida znajduje się poniżej elipsoidy WGS-84 | okno „Połączenie GPS” | [qgsgpsinformationwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsgpsinformationwidgetbase.ui) |
