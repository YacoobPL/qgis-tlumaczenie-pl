# timezone → strefa czasowa

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **22** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\btimezone(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Timezone | Strefa czasowa | okno „Ustawienia odbiorników GPS” → grupa „Właściwości znacznika czasu” | [qgsgpsoptionswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsgpsoptionswidgetbase.ui) |
| target timezone | docelowa strefa czasowa | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| AEST timezone object | obiekt strefy czasowej AEST | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| datetime with timezone | data i czas ze strefą czasową | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| UTC-03 timezone object | obiekt strefy czasowej UTC-03 | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| a valid timezone object | prawidłowy obiekt strefy czasowej | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| new timezone for datetime | nowa strefa czasowa dla daty i czasu | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| UTC+10:30 timezone object | obiekt strefy czasowej UTC+10:30 | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| the timezone (for example &quot;CEST&quot;) | strefa czasowa (na przykład &quot;CEST&quot;) | kod: klasa `QgsDateTimeEditConfig` | [qgsdatetimeeditconfig.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/editorwidgets/qgsdatetimeeditconfig.cpp#L446) |
| Converts a datetime object to a different timezone. | Konwertuje obiekt daty i czasu do innej strefy czasowej. | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| ID of timezone associated with the DATE_FIELD value | ID strefy czasowej powiązanej z wartością DATE_FIELD | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Returns the timezone object associated with a datetime value. | Zwraca obiekt strefy czasowej powiązany z wartością daty i czasu. | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Qt is built without Qt timezone support, cannot use fcnGetTimeZone | Qt skompilowano bez obsługi stref czasowych, nie można użyć fcnGetTimeZone | kod programu (bez przypisanej klasy) | [qgsexpressionfunction.cpp](https://github.com/qgis/QGIS/blob/master/src/core/expression/qgsexpressionfunction.cpp#L1517) |
| Qt is built without Qt timezone support, cannot use fcnSetTimeZone | Qt skompilowano bez obsługi stref czasowych, nie można użyć fcnSetTimeZone | kod programu (bez przypisanej klasy) | [qgsexpressionfunction.cpp](https://github.com/qgis/QGIS/blob/master/src/core/expression/qgsexpressionfunction.cpp#L1535) |
| Qt is built without Qt timezone support, cannot use fcnTimeZoneToId | Qt skompilowano bez obsługi stref czasowych, nie można użyć fcnTimeZoneToId | kod programu (bez przypisanej klasy) | [qgsexpressionfunction.cpp](https://github.com/qgis/QGIS/blob/master/src/core/expression/qgsexpressionfunction.cpp#L1568) |
| Qt is built without Qt timezone support, cannot use fcnTimeZoneFromId | Qt skompilowano bez obsługi stref czasowych, nie można użyć fcnTimeZoneFromId | kod programu (bez przypisanej klasy) | [qgsexpressionfunction.cpp](https://github.com/qgis/QGIS/blob/master/src/core/expression/qgsexpressionfunction.cpp#L1501) |
| Datetime from DATE_FIELD, converted to the 'Australia/Darwin' timezone | Data i czas z pola DATE_FIELD, przeliczone do strefy czasowej 'Australia/Darwin' | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Qt is built without Qt timezone support, cannot use fcnConvertTimeZone | Qt skompilowano bez obsługi stref czasowych, nie można użyć fcnConvertTimeZone | kod programu (bez przypisanej klasy) | [qgsexpressionfunction.cpp](https://github.com/qgis/QGIS/blob/master/src/core/expression/qgsexpressionfunction.cpp#L1552) |
| Datetime of 2020-01-01 10:00:00 with associated timezone 'Australia/Darwin' | Data i czas 2020-01-01 10:00:00 z przypisaną strefą czasową 'Australia/Darwin' | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Returns the ID string for a timezone object, using IDs from the IANA timezone database. | Zwraca ID obiektu strefy czasowej w postaci tekstu, używając identyfikatorów z bazy danych stref czasowych IANA. | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Creates a timezone object from a string ID (from the IANA timezone database). The ID must be one of the available system IDs or a valid UTC-with-offset ID. | Tworzy obiekt strefy czasowej na podstawie ID w postaci tekstu (z bazy danych stref czasowych IANA). ID musi być jednym z identyfikatorów dostępnych w systemie lub prawidłowym ID UTC z przesunięciem. | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Sets the timezone object associated with a datetime value, without changing the date or time components. This function can be used to replace the timezone for a datetime. | Ustawia obiekt strefy czasowej powiązany z wartością daty i czasu, bez zmiany składowych daty ani czasu. Funkcji tej można używać do zastąpienia strefy czasowej dla wartości daty i czasu. | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
