# timeout → limit czasu

Status: **do potwierdzenia**, pewność: wysoka. Rozbieżność z obecnym tłumaczeniem: tak (szac. 3 tekstów do poprawy).

Tekstów QGIS zawierających termin: **13** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\btimeout(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Timeout | Limit czasu | okno „MetaSearch” → karta „Ustawienia” → grupa „Serwer” | [maindialog.ui](https://github.com/qgis/QGIS/blob/master/python/plugins/MetaSearch/ui/maindialog.ui) |
| Timeout | Limit czasu | kod programu (bez przypisanej klasy) | [qgsdatabasequeryloggernode.cpp](https://github.com/qgis/QGIS/blob/master/src/app/devtools/querylogger/qgsdatabasequeryloggernode.cpp#L237) |
| Timeout | Limit czasu | okno „Konfiguracja certyfikatu” → grupa „Importuj certyfikat” | [qgsauthsslimportdialog.ui](https://github.com/qgis/QGIS/blob/master/src/ui/auth/qgsauthsslimportdialog.ui) |
| Show Timeouts | Pokazuj przekroczenia czasu | panel `QgsNetworkLoggerPanelBase` | [qgsnetworkloggerpanelbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsnetworkloggerpanelbase.ui) |
| Show Timeouts | Pokazuj przekroczenia czasu | panel `QgsProfilerPanelBase` | [qgsprofilerpanelbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsprofilerpanelbase.ui) |
| Network timeout | Limit czasu sieci | kod programu (bez przypisanej klasy) | [qgsnetworkaccessmanager.cpp](https://github.com/qgis/QGIS/blob/master/src/core/network/qgsnetworkaccessmanager.cpp#L52) |
| Request timeout | Limit czasu zapytania | panel `QgsAuthOAuth2Edit` → karta „Konfiguruj” → grupa „Zaawansowane” | [qgsauthoauth2edit.ui](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/gui/qgsauthoauth2edit.ui) |
| Authorization-related timeout | Limit czasu autoryzacji | panel `QgsAuthOAuth2Edit` → karta „Konfiguruj” → grupa „Zaawansowane” | [qgsauthoauth2edit.ui](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/gui/qgsauthoauth2edit.ui) |
| Timeout for network requests (ms) | Limit czasu dla zapytań sieciowych (ms) | okno „Opcje” → grupa „Ustawienia ogólne” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| Timeout for timed messages or dialogs | Czas wyświetlania komunikatów | okno „Opcje” → grupa „Program” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| TIMEOUT - Failed to connect to GPS device. | PRZEKROCZONO LIMIT CZASU - Połączenie z odbiornikiem GPS nie powiodło się. | kod: klasa `QgsAppGpsConnection` | [qgsappgpsconnection.cpp](https://github.com/qgis/QGIS/blob/master/src/app/gps/qgsappgpsconnection.cpp#L197) |
| If you haven't canceled the download manually, it might be caused by a timeout. In this case consider increasing the connection timeout value in QGIS options. | Jeśli nie przerwano połączenia ręcznie, najprawdopodobniej nastąpiło przekroczenie limitu czasu dla połączeń sieciowych. W tym wypadku rozważ zwiększenie limitu czasu w oknie głównych opcji QGIS-a. | kod: klasa `QgsPluginInstaller` | — |
| If you haven't canceled the download manually, it was most likely caused by a timeout. In this case consider increasing the connection timeout value in QGIS options window. | Jeśli nie przerwano połączenia ręcznie, najprawdopodobniej nastąpiło przekroczenie limitu czasu dla połączeń sieciowych. W tym wypadku rozważ zwiększenie limitu czasu w oknie głównych opcji QGIS-a. | kod: klasa `QgsPluginInstaller` | — |
