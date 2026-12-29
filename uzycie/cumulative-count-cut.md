# cumulative count cut → odcięcie wg skumulowanej liczebności

Status: **do dyskusji**, pewność: niska. Rozbieżność z obecnym tłumaczeniem: tak (szac. 6 tekstów do poprawy).

Tekstów QGIS zawierających termin: **6** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem (ustawionym ręcznie): `\bcumulative (pixel )?count\b|\bcumulative cut\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Cumulative Pixel Count Cut | histogram bez skrajnych wartości | okno „Opcje renderowania rastrowego” (tekst ustawiany w kodzie) | [qgsrasterrenderingoptions.cpp](https://github.com/qgis/QGIS/blob/master/src/app/options/qgsrasterrenderingoptions.cpp#L137) |
| Local Cumulative Cut Stretch | Wzmocnij kontrast (z odcięciem) do zasięgu widoku | Okno główne QGIS → pasek narzędzi „Raster” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Cumulative pixel count cut limits | Granice obcięcia histogramu | okno „Opcje renderowania rastrowego” → grupa „Wzmocnienie kontrastu” | [qgsrasterrenderingoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsrasterrenderingoptionsbase.ui) |
| Full Dataset Cumulative Cut Stretch | Wzmocnij kontrast (z odcięciem) do pełnego zakresu danych | Okno główne QGIS → pasek narzędzi „Raster” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Cumulative cut stretch using full dataset extent, default limits and estimated values. | Wzmocnij kontrast (z odcięciem) do pełnego zakresu danych | Okno główne QGIS → pasek narzędzi „Raster” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Local cumulative cut stretch using current extent, default limits and estimated values. | Wzmocnij kontrast (z odcięciem) do zasięgu widoku | Okno główne QGIS → pasek narzędzi „Raster” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
