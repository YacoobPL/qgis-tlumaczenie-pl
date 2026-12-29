# locator (locator bar) → pasek wyszukiwania

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 5 tekstów do poprawy).

Tekstów QGIS zawierających termin: **9** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\blocator(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Locator | Wyszukiwanie | kod: klasa `QCoreApplication` | [qgsoptions.cpp](https://github.com/qgis/QGIS/blob/master/src/app/options/qgsoptions.cpp#L179) |
| Locator | Wyszukiwanie | okno „Opcje” (tekst ustawiany w kodzie) | [qgsoptions.cpp](https://github.com/qgis/QGIS/blob/master/src/app/options/qgsoptions.cpp#L179) |
| Locator Filters | Filtry wyszukiwania | okno „Opcje” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| Trigger Locator | Włącz/wyłącz Locator | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L4207) |
| Locator filter prefix | Przedrostek filtra lokalizatora | kod programu (bez przypisanej klasy) | [qgslocator.cpp](https://github.com/qgis/QGIS/blob/master/src/core/locator/qgslocator.cpp#L37) |
| Locator filter enabled | Filtr lokalizatora włączony | kod programu (bez przypisanej klasy) | [qgslocator.cpp](https://github.com/qgis/QGIS/blob/master/src/core/locator/qgslocator.cpp#L33) |
| Locator filter default value | Domyślna wartość filtra lokalizatora | kod programu (bez przypisanej klasy) | [qgslocator.cpp](https://github.com/qgis/QGIS/blob/master/src/core/locator/qgslocator.cpp#L35) |
| Layers which can be queried with the locator search tool. | Warstwy, które można przeszukiwać za pomocą narzędzia wyszukiwania w pasku statusu. | kod: klasa `QgsLayerCapabilitiesModel` | [qgslayercapabilitiesmodel.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgslayercapabilitiesmodel.cpp#L137) |
| The feature display name is used in identify results, locator searches and the attribute table's dual view list. | Nazwa obiektu jest wykorzystywana w identyfikacji obiektów, wynikach wyszukiwania oraz na liście w widoku dzielonym tabeli atrybutów. | okno „Właściwości warstwy” → grupa „Nazwa obiektu” | [qgsvectorlayerpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsvectorlayerpropertiesbase.ui) |
