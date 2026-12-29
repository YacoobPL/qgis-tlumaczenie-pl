# subset string / provider filter → filtr dostawcy (danych); wyrażenie filtru warstwy

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 3 tekstów do poprawy).

Tekstów QGIS zawierających termin: **5** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bsubset[\s\-]*string(?:s|es|ed|d|ing)?\b|\bprovider[\s\-]*filter(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Set provider filter on %1 | Ustaw filtr dostawcy danych na %1 | okno „Kreator zapytań” (tekst ustawiany w kodzie) | [qgspointcloudquerybuilder.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgspointcloudquerybuilder.cpp#L79) |
| Invalid subset string %1 for %2 | Niepoprawny ciąg znaków %1dla %2 | kod: klasa `QgsDelimitedTextProvider` | [qgsdelimitedtextprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/delimitedtext/qgsdelimitedtextprovider.cpp#L1269) |
| Set provider filter on %1 (provider: %2) | Ustaw filtr dostawcy danych na %1 (dostawca: %2) | okno „Kreator zapytań” (tekst ustawiany w kodzie) | [qgsquerybuilder.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgsquerybuilder.cpp#L104) |
| Error in query. The subset string could not be set. | Błąd w zapytaniu. Nie można użyć podrzędnego ciągu znaków. | okno „Kreator zapytań” (tekst ustawiany w kodzie) | [qgsquerybuilder.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgsquerybuilder.cpp#L296) |
| A default value can be specified and it will be used when the temporal controller is not requesting any particular time. It is recommended to set a default temporal value here instead of using a provider filter because the provider filter will still be active… | Można określić wartość domyślną, która będzie używana, gdy kontroler czasu nie żąda konkretnego czasu. Zaleca się ustawienie tutaj domyślnej wartości czasu zamiast stosowania filtra dostawcy, ponieważ filtr dostawcy pozostanie aktywny podczas korzystania z kon… | okno „Ustawienia czasowe rastrów Postgis” → grupa „Parametry czasu” | [qgspostgresrastertemporalsettingswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgspostgresrastertemporalsettingswidgetbase.ui) |
