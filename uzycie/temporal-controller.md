# Temporal Controller → Panel sterowania czasem

Status: **do potwierdzenia**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 2 tekstów do poprawy).

Tekstów QGIS zawierających termin: **4** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bTemporal[\s\-]*Controller(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Temporal Controller | Sterowanie czasem | Okno główne QGIS → menu „Widok” → „Filtrowanie danych” (także pasek narzędzi „Nawigacja mapy”) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Temporal Controller | Sterowanie czasem | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L1442) |
| Temporal Controller Panel | Panel sterowania czasem | Okno główne QGIS → menu „Widok” → „Filtrowanie danych” (także pasek narzędzi „Nawigacja mapy”) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| A default value can be specified and it will be used when the temporal controller is not requesting any particular time. It is recommended to set a default temporal value here instead of using a provider filter because the provider filter will still be active… | Można określić wartość domyślną, która będzie używana, gdy kontroler czasu nie żąda konkretnego czasu. Zaleca się ustawienie tutaj domyślnej wartości czasu zamiast stosowania filtra dostawcy, ponieważ filtr dostawcy pozostanie aktywny podczas korzystania z kon… | okno „Ustawienia czasowe rastrów Postgis” → grupa „Parametry czasu” | [qgspostgresrastertemporalsettingswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgspostgresrastertemporalsettingswidgetbase.ui) |
