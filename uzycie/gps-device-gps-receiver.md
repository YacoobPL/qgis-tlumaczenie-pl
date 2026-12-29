# GPS device / GPS receiver → odbiornik GPS

Status: **do potwierdzenia**, pewność: wysoka. Rozbieżność z obecnym tłumaczeniem: tak (szac. 3 tekstów do poprawy).

Tekstów QGIS zawierających termin: **13** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bGPS[\s\-]*device(?:s|es|ed|d|ing)?\b|\bGPS[\s\-]*receiver(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| GPS Device Editor | Edytor odbiorników GPS | okno „Edytor odbiorników GPS” | [qgsfontoptionswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsfontoptionswidgetbase.ui) |
| GPS Device Editor (×2) | Ustawienia odbiorników GPS | okno „Ustawienia odbiorników GPS” | [qgsgpsdevicedialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsgpsdevicedialogbase.ui) |
| Connected to GPS device. | Połączono z odbiornikiem GPS. | kod: klasa `QgsAppGpsConnection` | [qgsappgpsconnection.cpp](https://github.com/qgis/QGIS/blob/master/src/app/gps/qgsappgpsconnection.cpp#L228) |
| Connecting to GPS device %1… | Łączenie z odbiornikiem GPS %1… | kod: klasa `QgsAppGpsConnection` | [qgsappgpsconnection.cpp](https://github.com/qgis/QGIS/blob/master/src/app/gps/qgsappgpsconnection.cpp#L159) |
| Disconnected from GPS device. | Rozłączono od odbiornika GPS. | kod: klasa `QgsAppGpsConnection` | [qgsappgpsconnection.cpp](https://github.com/qgis/QGIS/blob/master/src/app/gps/qgsappgpsconnection.cpp#L181) |
| TIMEOUT - Failed to connect to GPS device. | PRZEKROCZONO LIMIT CZASU - Połączenie z odbiornikiem GPS nie powiodło się. | kod: klasa `QgsAppGpsConnection` | [qgsappgpsconnection.cpp](https://github.com/qgis/QGIS/blob/master/src/app/gps/qgsappgpsconnection.cpp#L197) |
| GPS receiver configuration 2D/3D mode: Automatic or Manual | Tryb konfiguracji 2D/3D odbiornika GPS: automatyczny lub manualny | okno „Połączenie GPS” | [qgsgpsinformationwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsgpsinformationwidgetbase.ui) |
| Uploads data to a GPS device from the GPX standard format. | Wysyła dane ze standardowego formatu GPX do odbiornika GPS. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmgpsbabeltools.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmgpsbabeltools.cpp#L709) |
| Downloads data from a GPS device into the GPX standard format. | Pobiera dane z odbiornika GPS do standardowego formatu GPX. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmgpsbabeltools.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmgpsbabeltools.cpp#L501) |
| This algorithm uses the GPSBabel tool to upload data to a GPS device from the GPX standard format. | Algorytm wykorzystuje narzędzie GPSBabel do przesyłania danych do urządzenia GPS ze standardowego formatu GPX. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmgpsbabeltools.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmgpsbabeltools.cpp#L704) |
| This algorithm uses the GPSBabel tool to download data from a GPS device into the GPX standard format. | Algorytm wykorzystuje narzędzie GPSBabel do pobierania danych z urządzenia GPS do standardowego formatu GPX. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmgpsbabeltools.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmgpsbabeltools.cpp#L496) |
| If checked, the bearing reported by the GPS device will be ignored and the bearing will instead be calculated by the angle between the previous two GPS locations | Jeśli zaznaczone, azymut raportowany przez odbiornik GPS zostanie zignorowany i zostanie obliczony na podstawie kąta między dwiema poprzednimi lokalizacjami GPS | okno „Ustawienia odbiorników GPS” → grupa „Azymut GPS” | [qgsgpsoptionswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsgpsoptionswidgetbase.ui) |
