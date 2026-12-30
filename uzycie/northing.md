# northing → współrzędna północna

Status: **do dyskusji**, pewność: wysoka. Rozbieżność z obecnym tłumaczeniem: tak (szac. None tekstów do poprawy).

Tekstów QGIS zawierających termin: **10** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bnorthing(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Easting, Northing (Longitude, Latitude) | współrzędna wschodnia, współrzędna północna (długość, szerokość geograficzna) | okno „Właściwości projektu” (tekst ustawiany w kodzie) | [qgsprojectproperties.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsprojectproperties.cpp#L180) |
| Northing coordinate (point of interest) | Współrzędna północ-południe (punkt zainteresowania) | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Northing, Easting (Latitude, Longitude) | współrzędna północna, współrzędna wschodnia (szerokość, długość geograficzna) | okno „Właściwości projektu” (tekst ustawiany w kodzie) | [qgsprojectproperties.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsprojectproperties.cpp#L181) |
| Current map coordinate (Easting, Northing) | Aktualne współrzędne mapy (współrzędna północna i wschodnia) | kod: klasa `QgsStatusBarCoordinatesWidget` | [qgsstatusbarcoordinateswidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsstatusbarcoordinateswidget.cpp#L451) |
| Current map coordinate (Northing, Easting) | Aktualne współrzędne mapy (współrzędna wschodnia i północna) | kod: klasa `QgsStatusBarCoordinatesWidget` | [qgsstatusbarcoordinateswidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsstatusbarcoordinateswidget.cpp#L457) |
| Northing coordinate of a point on the plane | Współrzędna północ-południe punktu na płaszczyźnie | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Lower left easting and northing coordinates of map | Współrzędna wschód-zachód i współrzędna północ-południe lewego dolnego narożnika mapy | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Current map extent (Easting, Northing : Easting, Northing) | Bieżący zasięg mapy (współrzędna wschód-zachód, współrzędna północ-południe : współrzędna wschód-zachód, współrzędna północ-południe) | kod: klasa `QgsStatusBarCoordinatesWidget` | [qgsstatusbarcoordinateswidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsstatusbarcoordinateswidget.cpp#L451) |
| Current map coordinate (Northing, Easting : Northing, Easting) | Bieżąca współrzędna mapy (współrzędna północ-południe, współrzędna wschód-zachód : współrzędna północ-południe, współrzędna wschód-zachód) | kod: klasa `QgsStatusBarCoordinatesWidget` | [qgsstatusbarcoordinateswidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsstatusbarcoordinateswidget.cpp#L457) |
| Output easting and northing in first two columns of four column output | Zapisuj współrzędną wschód-zachód i współrzędną północ-południe w pierwszych dwóch kolumnach czterokolumnowego wyniku | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
