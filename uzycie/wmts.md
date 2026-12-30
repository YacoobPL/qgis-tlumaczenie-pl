# WMTS → WMTS (skrót bez tłumaczenia); w opisach: usługa przeglądania (WMS/WMTS)

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **10** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `(?-i:\bWMTS\b)`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| WMTS | WMTS | okno „Właściwości projektu” | [qgsprojectpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsprojectpropertiesbase.ui) |
| WMTS | WMTS | kod: klasa `QgsWmsProvider` | [qgswmsprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wms/qgswmsprovider.cpp#L3077) |
| Add WMS/WMTS | Dodaj WMS/WMTS | okno „MetaSearch” | [maindialog.ui](https://github.com/qgis/QGIS/blob/master/python/plugins/MetaSearch/ui/maindialog.ui) |
| WMS/WMTS Options | Opcje WMS/WMTS | okno „Utwórz nowe połączenie” | [qgsnewhttpconnectionbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsnewhttpconnectionbase.ui) |
| WMTS capabilities | Capabilities WMTS | okno „Właściwości projektu” → karta „WMTS” | [qgsprojectpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsprojectpropertiesbase.ui) |
| Add WMS/WMTS Layer… | Dodaj warstwę WMS/WMTS… | Okno główne QGIS → menu „Warstwa” → „Dodaj warstwę” (także pasek narzędzi „Zarządzanie warstwami”) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Publish WMS/WMTS data source uri | Publikuj URI źródła danych WMS/WMTS | okno „Właściwości warstwy rastrowej” | [qgsrasterlayerpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsrasterlayerpropertiesbase.ui) |
| WMTS server-side tile pixel ratio | Współczynnik pikseli kafelków po stronie serwera WMTS | okno „Utwórz nowe połączenie” → grupa „Opcje WMS/WMTS” | [qgsnewhttpconnectionbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsnewhttpconnectionbase.ui) |
| Ignore axis orientation (WMS 1.3/WMTS) | Ignoruj orientację osi (WMS 1.3/WMTS) | okno „Utwórz nowe połączenie” → grupa „Opcje WMS/WMTS” | [qgsnewhttpconnectionbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsnewhttpconnectionbase.ui) |
| Default expiration period for WMS-C/WMTS tiles (hours) | Domyślny czas przedawnienia dla kafli WMS-C/WMTS (w godzinach) | okno „Opcje” → grupa „Ustawienia ogólne” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
