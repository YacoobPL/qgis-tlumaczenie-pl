# temporary scratch layer / memory layer → warstwa tymczasowa

Status: **do dyskusji**, pewność: niska. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **16** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\btemporary[\s\-]*scratch[\s\-]*layer(?:s|es|ed|d|ing)?\b|\bmemory[\s\-]*layer(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Temporary Scratch Layer | Warstwa tymczasowa | okno „Zapisz warstwę chmury punktów jako” (tekst ustawiany w kodzie) | [qgspointcloudlayersaveasdialog.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/pointcloud/qgspointcloudlayersaveasdialog.cpp#L589) |
| Cannot get memory layer. | Nie można pozyskać warstwy tymczasowej. | kod programu (bez przypisanej klasy) | [qgsmimedatautils.cpp](https://github.com/qgis/QGIS/blob/master/src/core/qgsmimedatautils.cpp#L130) |
| Temporary Scratch Layer… | Nowa warstwa tymczasowa… | Okno główne QGIS → menu „Edycja” → „Wklej obiekty jako” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| New Temporary Scratch Layer | Nowa warstwa tymczasowa | Okno główne QGIS → menu „Warstwa” → „Stwórz warstwę” (także pasek narzędzi „Zarządzanie źródłami danych”) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| New Temporary Scratch Layer | Nowa tymczasowa warstwa robocza | okno „Nowa warstwa tymczasowa” (tekst ustawiany w kodzie) | [qgsnewmemorylayerdialog.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgsnewmemorylayerdialog.cpp#L340) |
| New Temporary Scratch Layer | Nowa warstwa tymczasowa | okno „Nowa warstwa tymczasowa” | [qgsnewmemorylayerdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsnewmemorylayerdialogbase.ui) |
| Create memory layer provider | Utwórz dostawcę warstwy tymczasowej w pamięci | kod programu (bez przypisanej klasy) | [qgsproviderregistry.cpp](https://github.com/qgis/QGIS/blob/master/src/core/providers/qgsproviderregistry.cpp#L186) |
| New Temporary Scratch Layer… | Nowa warstwa tymczasowa… | Okno główne QGIS → menu „Warstwa” → „Stwórz warstwę” (także pasek narzędzi „Zarządzanie źródłami danych”) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Could not create memory layer | Nie można utworzyć warstwy w pamięci | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsprocessingutils.cpp](https://github.com/qgis/QGIS/blob/master/src/core/processing/qgsprocessingutils.cpp#L995) |
| Create mesh memory layer provider | Utwórz dostawcę warstwy tymczasowej siatki w pamięci | kod programu (bez przypisanej klasy) | [qgsproviderregistry.cpp](https://github.com/qgis/QGIS/blob/master/src/core/providers/qgsproviderregistry.cpp#L190) |
| str: 'memory:' to store result in temporary memory layer | str: 'memory:' w celu zachowania wyników jako warstwa tymczasowa | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsprocessingparametertypeimpl.h](https://github.com/qgis/QGIS/blob/master/src/core/processing/qgsprocessingparametertypeimpl.h#L1445) |
| Could not make temporary scratch layer permanent. Error: %1 | Nie można zapisać warstwy tymczasowej. Błąd: %1 | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L8477) |
| Paste features in clipboard into a new temporary scratch layer. | Wklej obiekty ze schowka do nowej warstwy tymczasowej. | Okno główne QGIS → menu „Edycja” → „Wklej obiekty jako” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Temporary scratch layer only! Contents will be discarded after closing this project | To jest tylko warstwa tymczasowa! Zawartość zostanie utracona po zamknięciu projektu | kod: klasa `QgsLayerTreeViewMemoryIndicatorProvider` | [qgslayertreeviewmemoryindicator.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgslayertreeviewmemoryindicator.cpp#L66) |
| Warning: Temporary scratch layers are not saved and will be discarded when QGIS is closed. | Uwaga: Warstwy tymczasowe nie są zapisywane na dysku i ich zawartość jest tracona po zamknięciu QGIS. | okno „Nowa warstwa tymczasowa” | [qgsnewmemorylayerdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsnewmemorylayerdialogbase.ui) |
| This project includes one or more temporary scratch layers. These layers are not saved to disk and their contents will be permanently lost. Are you sure you want to proceed? | Ten projekt zawiera jedną lub więcej warstw tymczasowych. Warstwy te nie są zapisane na dysku i ich zawartość zostanie nieodwracalnie utracona. Kontynuować? | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L14087) |
