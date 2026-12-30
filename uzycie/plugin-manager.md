# Plugin Manager → Menedżer wtyczek

Status: **do potwierdzenia**, pewność: wysoka. Rozbieżność z obecnym tłumaczeniem: tak (szac. None tekstów do poprawy).

Tekstów QGIS zawierających termin: **5** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bPlugin[\s\-]*Manager(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Plugin manager | Zarządzanie wtyczkami | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L1337) |
| Plugin Manager | Zarządzanie wtyczkami QGIS | okno „Zarządzanie wtyczkami QGIS” | [qgspluginmanagerbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgspluginmanagerbase.ui) |
| You can download a more complete set of cpt-city gradients by installing the "Color Ramp Manager" plugin (you must enable Experimental plugins in the plugin manager). | Możesz pobrać więcej gradientów cpt-city instalując wtyczkę "Color Ramp Manager". Musi być aktywna opcja wyświetlania wtyczek eksperymentalnych. | okno „Paleta kolorów cpt-city” (tekst ustawiany w kodzie) | [qgscptcitycolorrampdialog.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/symbology/qgscptcitycolorrampdialog.cpp#L465) |
| If this function is enabled, QGIS will inform you every 3 days when a plugin update is available. Otherwise, fetching repositories will be performed during opening of the Plugin Manager window. | Jeśli ta funkcja jest włączona, QGIS będzie informował co 3 dni o dostępności aktualizacji wtyczki. W przeciwnym razie pobieranie repozytoriów będzie wykonywane podczas otwierania okna Zarządzania wtyczkami. . | okno „Zarządzanie wtyczkami QGIS” → grupa „Poszukuj aktualizacji przy starcie” | [qgspluginmanagerbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgspluginmanagerbase.ui) |
| Error - cpt-city gradient files not found. You have two means of installing them: 1) Install the "Color Ramp Manager" python plugin (you must enable Experimental plugins in the plugin manager) and use it to download latest cpt-city package. You can install the… | Błąd - nie znaleziono plików (cpt-city) z gradientami. Można je doinstalować na dwa sposoby: 1) Zainstaluj wtyczkę "Color Ramp Manager" (należy zaznaczyć pobieranie również wtyczek eksperymentalnych) i wykorzystaj ją do pobrania najnowszego pakietu cpt-city. M… | okno „Paleta kolorów cpt-city” (tekst ustawiany w kodzie) | [qgscptcitycolorrampdialog.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/symbology/qgscptcitycolorrampdialog.cpp#L80) |
