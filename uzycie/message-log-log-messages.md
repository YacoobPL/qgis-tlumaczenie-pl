# message log / log messages → dziennik komunikatów (panel: Dziennik komunikatów)

Status: **do potwierdzenia**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 4 tekstów do poprawy).

Tekstów QGIS zawierających termin: **17** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bmessage[\s\-]*log(?:s|es|ed|d|ing)?\b|\blog[\s\-]*messages(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Log Messages | Komunikaty | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L1569) |
| View message log | Zobacz dziennik komunikatów | kod: klasa `Python` | — |
| Message log empty | Dziennik komunikatów jest pusty | okno „Komunikaty QGIS” | [qgsmessagelogviewer.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsmessagelogviewer.ui) |
| Message log truncated | Dziennik komunikatów wyczyszczony | okno „Komunikaty QGIS” (tekst ustawiany w kodzie) | [qgsmessagelogviewer.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgsmessagelogviewer.cpp#L187) |
| Message log truncated | Dziennik komunikatów został skrócony | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsprocessingalgorithmwidgetbase.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/processing/qgsprocessingalgorithmwidgetbase.cpp#L1041) |
| Message log truncated | Dziennik komunikatów wyczyszczony | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsprocessingfeedback.cpp](https://github.com/qgis/QGIS/blob/master/src/core/processing/qgsprocessingfeedback.cpp#L67) |
| See message log (Python Error) for more details. | Zobacz dziennik błędów Pythona, aby uzyskać więcej szczegółów. | kod: klasa `Python` | — |
| Connection failed - consult message log for details. | Połączenie nie udało się - więcej informacji znajdziesz w dzienniku. | okno „Utwórz nowe połączenie Oracle” (tekst ustawiany w kodzie) | [qgsoraclenewconnection.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/oracle/qgsoraclenewconnection.cpp#L223) |
| Connection failed - consult message log for details. | Połączenie nie udało się - więcej informacji znajdziesz w dzienniku. | okno „Utwórz nowe połączenie PostgreSQL” (tekst ustawiany w kodzie) | [qgspgnewconnection.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/postgres/qgspgnewconnection.cpp#L285) |
| layer is not valid, check the log messages for more information | warstwa jest nieprawidłowa, sprawdź komunikaty w dzienniku, aby uzyskać więcej informacji | kod programu (bez przypisanej klasy) | [qgsapplayertreeviewmenuprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsapplayertreeviewmenuprovider.cpp#L306) |
| Error when creating a layer. Check message log for more details. | Błąd podczas tworzenia warstwy. Sprawdź dziennik komunikatów, aby uzyskać więcej szczegółów. | kod: klasa `QgsSpatiaLiteSourceSelect` | [qgsspatialitesourceselect.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/spatialite/qgsspatialitesourceselect.cpp#L443) |
| Please check the message log for further info. | Sprawdź komunikaty , aby uzyskać więcej informacji. | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L17018) |
| Failed to import layer %1! See the OGR panel in the message logs for details. | Import warstwy %1 nie powiódł się! Sprawdź szczegóły w panelu OGR w dzienniku komunikatów. | kod programu (bez przypisanej klasy) | [qgsgeopackagerasterwriter.cpp](https://github.com/qgis/QGIS/blob/master/src/core/providers/ogr/qgsgeopackagerasterwriter.cpp#L67) |
| Failed to open source layer %1! See the OGR panel in the message logs for details. | Otwieranie warstwy %1 nie powiodło się! Sprawdź szczegóły w panelu OGR w dzienniku komunikatów. | kod programu (bez przypisanej klasy) | [qgsgeopackagerasterwriter.cpp](https://github.com/qgis/QGIS/blob/master/src/core/providers/ogr/qgsgeopackagerasterwriter.cpp#L58) |
| An error occurred while performing the calculation using OpenCL. See OpenCL log messages for details. | Wystąpił błąd podczas obliczeń z użyciem OpenCL. Szczegółowe informacje znajdują się w dzienniku OpenCL. | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L6493) |
| %1 is an invalid layer and cannot be loaded. Please check the message log for further info. | %1 jest nieprawidłową warstwą i nie można jej wczytać. Sprawdź dziennik komunikatów , aby uzyskać więcej informacji. | kod programu (bez przypisanej klasy) | [qgsapplayerhandling.cpp](https://github.com/qgis/QGIS/blob/master/src/app/layers/qgsapplayerhandling.cpp#L1351) |
| You can check the 'Log Messages Panel' in QGIS main window to find more information about the execution of the algorithm. | Możesz sprawdzić 'Panel dziennika komunikatów' w głównym oknie QGIS, aby uzyskać więcej informacji o wykonaniu algorytmu. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsprocessingpostprocessor.cpp](https://github.com/qgis/QGIS/blob/master/src/core/processing/qgsprocessingpostprocessor.cpp#L313) |
