# WCS → WCS (skrót bez tłumaczenia); w opisach: usługa pobierania (WFS/WCS)

Status: **do potwierdzenia**, pewność: wysoka. Rozbieżność z obecnym tłumaczeniem: tak (szac. None tekstów do poprawy).

Tekstów QGIS zawierających termin: **18** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `(?-i:\bWCS\b)`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| WCS | WCS | kod programu (bez przypisanej klasy) | [qgswcsprovidergui.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wcs/qgswcsprovidergui.cpp#L36) |
| WCS | WCS | okno „Właściwości projektu” | [qgsprojectpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsprojectpropertiesbase.ui) |
| WCS | WCS | kod: klasa `QgsWcsCapabilities` | [qgswcscapabilities.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wcs/qgswcscapabilities.cpp#L157) |
| WCS | WCS | kod: klasa `QgsWcsDownloadHandler` | [qgswcsprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wcs/qgswcsprovider.cpp#L1695) |
| WCS | WCS | kod: klasa `QgsWcsProvider` | [qgswcsprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wcs/qgswcsprovider.cpp#L598) |
| Add WCS | Dodaj WCS | okno „MetaSearch” | [maindialog.ui](https://github.com/qgis/QGIS/blob/master/python/plugins/MetaSearch/ui/maindialog.ui) |
| WCS Info | WCS Info | kod: klasa `QgsWcsProvider` | [qgswcsprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wcs/qgswcsprovider.cpp#L1316) |
| WCS Options | Opcje WCS | okno „Utwórz nowe połączenie” (tekst ustawiany w kodzie) | [qgsnewhttpconnection.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgsnewhttpconnection.cpp#L167) |
| Add WCS Layer… | Dodaj warstwę WCS… | Okno główne QGIS → menu „Warstwa” → „Dodaj warstwę” (także pasek narzędzi „Zarządzanie warstwami”) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| WCS capabilities | Capabilities WCS | okno „Właściwości projektu” → karta „WCS” | [qgsprojectpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsprojectpropertiesbase.ui) |
| The WCS vendor also reported: | Dostarczyciel WCS przekazuje również: | kod: klasa `QgsWcsProvider` | [qgswcsprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wcs/qgswcsprovider.cpp#L1085) |
| WMS/WFS/WCS Server Configuration | Konfiguracja serwera WMS/WFS/WCS | okno „Właściwości projektu” | [qgsprojectpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsprojectpropertiesbase.ui) |
| Could not get WCS capabilities: %1 | Nie można otrzymać capabilities WCS: %1 | kod: klasa `QgsWcsCapabilities` | [qgswcscapabilities.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wcs/qgswcscapabilities.cpp#L513) |
| Could not get WCS Service Exception at %1 at line %2 column %3 Response was: %4 | Nie można pobrać WCS Service Exception w %1: wiersz %2, kolumna %3 Odpowiedź: %4 | kod: klasa `QgsWcsProvider` | [qgswcsprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wcs/qgswcsprovider.cpp#L996) |
| WCS server version %1 is not supported by QGIS (supported versions: 1.0.0, 1.1.0, 1.1.2) | WCS serwer w wersji %1 nie jest obsługiwany przez QGIS. Obsługiwane wersje to 1.00, 1.1.0 oraz 1.1.2. | kod: klasa `QgsWcsCapabilities` | [qgswcscapabilities.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wcs/qgswcscapabilities.cpp#L535) |
| Could not get WCS capabilities: %1 at line %2 column %3 This is probably due to an incorrect WCS Server URL. Response was: %4 | Nie można otrzymać capabilities WCS: %1 w linii %2 kolumnie %3 Może to być spowodowane niepoprawnym adresem URL serwera WCS. Odpowiedź: %4 | kod: klasa `QgsWcsCapabilities` | [qgswcscapabilities.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wcs/qgswcscapabilities.cpp#L851) |
| Could not get WCS capabilities in the expected format (DTD): no %1 found. This might be due to an incorrect WCS Server URL. Tag: %3 Response was: %4 | Nie można pozyskać Capabilities WCS w oczekiwanym formacie (DTD): nie znaleziono %1. Może to być spowodowane nieprawidłowym adresem serwera WCS. Tag: %3 Odpowiedź serwera: %4 | kod: klasa `QgsWcsCapabilities` | [qgswcscapabilities.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wcs/qgswcscapabilities.cpp#L519) |
| The server returned a compressed response that exceeds the safety check limits. This is likely due to a large number of layers or complex capabilities. If you trust this server you can disable this check in the WCS server connection settings. | Serwer zwrócił skompresowaną odpowiedź, która przekracza limity kontroli bezpieczeństwa. Jest to prawdopodobnie spowodowane dużą liczbą warstw lub złożonością możliwości usługi. Jeśli ufasz temu serwerowi, możesz wyłączyć tę kontrolę w ustawieniach połączenia… | kod: klasa `QgsWcsCapabilities` | [qgswcscapabilities.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wcs/qgswcscapabilities.cpp#L454) |
