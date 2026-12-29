# certificate identity → tożsamość (certyfikat tożsamości)

Status: **do potwierdzenia**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **12** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bcertificate[\s\-]*identity(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Remove Certificate Identity | Usuń tożsamość certyfikatu | okno „Edytor certyfikatów tożsamości” (tekst ustawiany w kodzie) | [qgsauthidentitieseditor.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/auth/qgsauthidentitieseditor.cpp#L311) |
| No certificate identity found for id: %1 | Brak tożsamości certyfikatu dla ID: %1 | kod: klasa `QgsAuthConfigurationStorageDb` | [qgsauthconfigurationstoragedb.cpp](https://github.com/qgis/QGIS/blob/master/src/core/auth/qgsauthconfigurationstoragedb.cpp#L594) |
| Failed to remove certificate identity '%1' | Usunięcie tożsamości certyfikatu '%1' nie powiodło się | kod: klasa `QgsAuthConfigurationStorageDb` | [qgsauthconfigurationstoragedb.cpp](https://github.com/qgis/QGIS/blob/master/src/core/auth/qgsauthconfigurationstoragedb.cpp#L588) |
| Certificate identity id already in the list: %1 | ID tożsamości certyfikatu jest już na liście: %1 | kod: klasa `QgsAuthManager` | [qgsauthmanager.cpp](https://github.com/qgis/QGIS/blob/master/src/core/auth/qgsauthmanager.cpp#L2440) |
| Retrieved more than one certificate identity for id: %1 | Pobrano więcej niż jedną tożsamość certyfikatu dla ID: %1 | kod: klasa `QgsAuthConfigurationStorageDb` | [qgsauthconfigurationstoragedb.cpp](https://github.com/qgis/QGIS/blob/master/src/core/auth/qgsauthconfigurationstoragedb.cpp#L456) |
| Retrieve certificate identity bundle: FAILED to create certificate | Pobieranie pakietu tożsamości certyfikatu: utworzenie certyfikatu NIE POWIODŁO SIĘ | kod: klasa `QgsAuthConfigurationStorageDb` | [qgsauthconfigurationstoragedb.cpp](https://github.com/qgis/QGIS/blob/master/src/core/auth/qgsauthconfigurationstoragedb.cpp#L449) |
| Retrieve certificate identity bundle: FAILED to create private key | Pobieranie pakietu tożsamości certyfikatu: utworzenie klucza prywatnego NIE POWIODŁO SIĘ | kod: klasa `QgsAuthConfigurationStorageDb` | [qgsauthconfigurationstoragedb.cpp](https://github.com/qgis/QGIS/blob/master/src/core/auth/qgsauthconfigurationstoragedb.cpp#L443) |
| Failed to retrieve certificate identity for id: %1: certificate is NULL | Nie powiodło się pobranie tożsamości certyfikatu dla ID: %1: certyfikat ma wartość NULL | kod: klasa `QgsAuthConfigurationStorageDb` | [qgsauthconfigurationstoragedb.cpp](https://github.com/qgis/QGIS/blob/master/src/core/auth/qgsauthconfigurationstoragedb.cpp#L395) |
| Authentication database contains more than one certificate identity for id: %1 | Baza danych uwierzytelniania zawiera więcej niż jedną tożsamość certyfikatu dla ID: %1 | kod: klasa `QgsAuthConfigurationStorageDb` | [qgsauthconfigurationstoragedb.cpp](https://github.com/qgis/QGIS/blob/master/src/core/auth/qgsauthconfigurationstoragedb.cpp#L401) |
| Remove certificate identity: FAILED to remove certificate identity from storage: %1 | Usuwanie tożsamości certyfikatu: usunięcie tożsamości certyfikatu z magazynu NIE POWIODŁO SIĘ: %1 | kod: klasa `QgsAuthManager` | [qgsauthmanager.cpp](https://github.com/qgis/QGIS/blob/master/src/core/auth/qgsauthmanager.cpp#L2504) |
| Store certificate identity: FAILED to store certificate identity in default storage | Zapisywanie tożsamości certyfikatu: nie powiodło się zapisanie tożsamości certyfikatu w domyślnym magazynie | kod: klasa `QgsAuthManager` | [qgsauthmanager.cpp](https://github.com/qgis/QGIS/blob/master/src/core/auth/qgsauthmanager.cpp#L2258) |
| Are you sure you want to remove the selected certificate identity from the database? Operation can NOT be undone! | Czy na pewno chcesz usunąć wybraną tożsamość certyfikatu z bazy danych? Operacji NIE można cofnąć! | okno „Edytor certyfikatów tożsamości” (tekst ustawiany w kodzie) | [qgsauthidentitieseditor.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/auth/qgsauthidentitieseditor.cpp#L312) |
