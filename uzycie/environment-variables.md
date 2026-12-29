# environment variables → zmienne środowiskowe

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **3** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\benvironment[\s\-]*variables(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Current environment variables (read-only - bold indicates modified at startup) | Aktualne zmienne środowiskowe (tylko do odczytu; pogrubienie - zmodyfikowane przy uruchomieniu) | okno „Opcje” → grupa „Zmienne środowiskowe” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| Address and port (default: "localhost:8000") address and port can also be specified with the environment variables QGIS_SERVER_ADDRESS and QGIS_SERVER_PORT. | Adres i port (domyślnie: "localhost:8000") adres i port można również określić za pomocą zmiennych środowiskowych QGIS_SERVER_ADDRESS i QGIS_SERVER_PORT. | kod programu (bez przypisanej klasy) | [qgis_mapserver.cpp](https://github.com/qgis/QGIS/blob/master/src/server/qgis_mapserver.cpp#L546) |
| Gets an environment variable and returns its content as a string. If the variable is not found, NULL will be returned. This is handy to inject system specific configuration like drive letters or path prefixes. Definition of environment variables depends on the… | Pobiera zmienną środowiskową i zwraca jej zawartość jako tekst (ciąg znaków). Jeśli nie znaleziono zmiennej, zwracana jest wartość NULL. Ułatwia to wprowadzanie konfiguracji specyficznej dla systemu, takiej jak litery dysków lub przedrostki ścieżek. Sposób def… | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
