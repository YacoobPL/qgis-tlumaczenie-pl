# proxy → serwer proxy; proxy (w zwięzłych etykietach)

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **11** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bproxy(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Proxy | Proxy | okno „Utwórz nowe połączenie SAP HANA” → grupa „Informacja o połączeniu” | [qgshananewconnectionbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgshananewconnectionbase.ui) |
| Proxy type | Typ proxy | okno „Opcje” → grupa „Użyj serwera proxy do dostępu do sieci” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| Enable proxy | Włącz proxy | okno „Utwórz nowe połączenie SAP HANA” → grupa „Informacja o połączeniu” → karta „Proxy” | [qgshananewconnectionbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgshananewconnectionbase.ui) |
| Default uses system's proxy | domyślny (Default) oznacza użycie systemowego proxy | okno „Opcje” → grupa „Użyj serwera proxy do dostępu do sieci” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| filter,proxy,redirect,route | filter,proxy,redirect,route | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmfilter.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmfilter.cpp#L40) |
| https://mysite.com/proxy.jsp? | https://mysite.com/proxy.jsp? | okno „Utwórz nowe połączenie” → grupa „Szczegóły połączenia” | [qgsnewarcgisrestconnectionbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsnewarcgisrestconnectionbase.ui) |
| Proxy authentication required | Wymagane uwierzytelnienie proxy | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L16995) |
| No proxy for (URLs starting with) | Nie używaj proxy dla (adresów URL rozpoczynających się od) | okno „Opcje” → grupa „Użyj serwera proxy do dostępu do sieci” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| HTTP address Proxy Prefix of the Web Map Server | Adres HTTP z przedrostkiem proxy serwera WMS (Web Map Server) | okno „Utwórz nowe połączenie” → grupa „Szczegóły połączenia” | [qgsnewarcgisrestconnectionbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsnewarcgisrestconnectionbase.ui) |
| Several WMS servers have been added to the server list. Note that if you access the Internet via a web proxy, you will need to set the proxy settings in the QGIS options dialog. | Serwery WMS zostały dodane do listy. Jeśli łączysz się z internetem przez serwer proxy, konieczne może okazać się skonfigurowanie ustawień proxy w oknie dialogowym QGIS. | okno „Dodaj warstwę WMS” (tekst ustawiany w kodzie) | [qgsowssourceselect.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgsowssourceselect.cpp#L653) |
| Server response is 200 OK, but doesn't contain plugin metadata. This is most likely caused by a proxy or a wrong repository URL. You can configure proxy settings in QGIS options. | Odpowiedź serwera jest poprawna (200 OK), lecz nie zawiera metadanych wtyczek. Jest to najprawdopodobniej spowodowane przez proxy lub błędny adres URL repozytorium. Możesz skonfigurować ustawienia proxy w głównych opcjach QGIS-a. | kod: klasa `QgsPluginInstaller` | — |
