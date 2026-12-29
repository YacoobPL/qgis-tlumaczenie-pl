# connection string → parametry połączenia

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 1 tekstów do poprawy).

Tekstów QGIS zawierających termin: **4** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem (ustawionym ręcznie): `\bconnection (string|uri|parameters?)\b|\bdata ?source uri\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| No authcfg in Data Source URI | Brak authcfg w URI źródła danych | kod: klasa `QgsAuthConfigUriEdit` | [qgsauthconfigselect.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/auth/qgsauthconfigselect.cpp#L360) |
| Provider connection parameter (×2) | Parametry połączenia dostawcy | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsprocessingwidgetwrapperimpl.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/processing/qgsprocessingwidgetwrapperimpl.cpp#L5851) |
| Publish WMS/WMTS data source uri | Publikuj URI źródła danych WMS/WMTS | okno „Właściwości warstwy rastrowej” | [qgsrasterlayerpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsrasterlayerpropertiesbase.ui) |
