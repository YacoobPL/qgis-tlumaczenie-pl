# materialized view → widok zmaterializowany

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **9** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bmaterialized[\s\-]*view(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Materialized view | Widok zmaterializowany | kod: klasa `QgsPGSchemaItem` | [qgspostgresdataitems.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/postgres/qgspostgresdataitems.cpp#L323) |
| Materialized View | Widok zmaterializowany | kod: klasa `QgsPostgresDataItemGuiProvider` | [qgspostgresdataitemguiprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/postgres/qgspostgresdataitemguiprovider.cpp#L366) |
| Refresh Materialized View | Odśwież widok zmaterializowany | kod programu (bez przypisanej klasy) | [qgspostgresdataitemguiprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/postgres/qgspostgresdataitemguiprovider.cpp#L688) |
| Refresh Materialized View… | Odśwież widok zmaterializowany… | kod: klasa `QgsPostgresDataItemGuiProvider` | [qgspostgresdataitemguiprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/postgres/qgspostgresdataitemguiprovider.cpp#L182) |
| Materialized view '%1' refreshed successfully. | Widok zmaterializowany '%1' został pomyślnie odświeżony. | kod: klasa `QgsPostgresDataItemGuiProvider` | [qgspostgresdataitemguiprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/postgres/qgspostgresdataitemguiprovider.cpp#L724) |
| This option is only available for views and materialized views. | Ta opcja jest dostępna tylko dla widoków i widoków zmaterializowanych. | kod: klasa `QgsPgTableModel` | [qgspgtablemodel.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/postgres/qgspgtablemodel.cpp#L230) |
| Are you sure you want to refresh the materialized view "%1.%2"? This will update all data within the table. | Czy na pewno chcesz odświeżyć widok zmaterializowany "%1.%2"? Spowoduje to zaktualizowanie wszystkich danych w tabeli. | kod programu (bez przypisanej klasy) | [qgspostgresdataitemguiprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/postgres/qgspostgresdataitemguiprovider.cpp#L689) |
| Enable check for primary key unicity when loading views and materialized views. This option can make loading of large datasets significantly slower. | Włącz sprawdzanie jedności klucza głównego podczas wczytywania widoków i widoków zmaterializowanych. Ta opcja może znacznie spowolnić wczytywanie dużych zestawów danych. | kod: klasa `QgsPgTableModel` | [qgspgtablemodel.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/postgres/qgspgtablemodel.cpp#L52) |
| Speed up project loading by skipping data checks in PostgreSQL layers. Useful in QGIS server context or project with huge database views or materialized views. | Przyspiesz wczytywanie projektu, pomijając sprawdzanie danych w warstwach PostgreSQL. Przydatny w kontekście serwera QGIS lub projekcie z dużymi widokami lub widokami zmaterializowanymi. | okno „Właściwości projektu” → grupa „Ustawienia zaawansowane” | [qgsprojectpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsprojectpropertiesbase.ui) |
