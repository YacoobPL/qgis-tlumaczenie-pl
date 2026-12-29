# browser panel → panel Przeglądarka

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **4** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bbrowser[\s\-]*panel(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Show Browser Panel | Pokaż panel przeglądarki | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L1471) |
| Paths hidden from browser panel | Ścieżki ukryte w panelu przeglądarki | okno „Opcje” → grupa „Ścieżki ukryte w przeglądarce” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| Exports a vector layer to a SpatiaLite database, creating a new table. Prior to this a connection between QGIS and the SpatiaLite database has to be created (for example through the QGIS Browser panel). | Eksportuje warstwę wektorową do bazy danych SpatiaLite, tworząc nową tabelę. Wcześniej należy utworzyć połączenie między QGIS a bazą danych SpatiaLite, na przykład za pomocą panelu przeglądarki QGIS. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmexporttospatialiteregistered.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmexporttospatialiteregistered.cpp#L58) |
| This algorithm exports a vector layer to a PostgreSQL database, creating a new table. Prior to this a connection between QGIS and the PostgreSQL database has to be created (for example through the QGIS Browser panel). | Algorytm eksportuje warstwę wektorową do bazy danych PostgreSQL, tworząc nową tabelę. Przed wykonaniem tej operacji należy utworzyć połączenie między QGIS a bazą danych PostgreSQL (na przykład za pomocą panelu Przeglądarka). | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmexporttopostgresql.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmexporttopostgresql.cpp#L74) |
