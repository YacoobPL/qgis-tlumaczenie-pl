# warp (reproject) → Zmień układ współrzędnych (warp)

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 3 tekstów do poprawy).

Tekstów QGIS zawierających termin: **9** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bwarp(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Warping %1 | Przekształcanie %1 | kod: klasa `QgsImageWarperTask` | [qgsimagewarper.cpp](https://github.com/qgis/QGIS/blob/master/src/app/georeferencer/qgsimagewarper.cpp#L356) |
| Warping %1 | Przekształcanie %1 | kod: klasa `QgsVectorWarperTask` | [qgsvectorwarper.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/georeferencing/qgsvectorwarper.cpp#L100) |
| Warp (reproject) | Zmień odwzorowanie | kod: klasa `warp` | — |
| Error occurred while warping image. | Wystąpił błąd podczas przekształcania obrazu. | kod: klasa `QgsGeoreferencerMainWindow` | [qgsgeorefmainwindow.cpp](https://github.com/qgis/QGIS/blob/master/src/app/georeferencer/qgsgeorefmainwindow.cpp#L1781) |
| transform,reprojection,crs,srs,warp | transform,reprojection,crs,srs,warp | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmtransform.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmtransform.cpp#L80) |
| Use multithreaded warping implementation | Reprojekcja wielowątkowa | kod: klasa `ClipRasterByMask` | — |
| Use multithreaded warping implementation | Reprojekcja wielowątkowa | kod: klasa `warp` | — |
| assign,set,transform,reproject,crs,srs,warp | assign,set,transform,reproject,crs,srs,warp | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmassignprojection.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmassignprojection.cpp#L38) |
| Changing this option does not modify the original data source or perform any reprojection of the raster layer. Rather, it can be used to override the layer's CRS within this project if it could not be detected or has been incorrectly detected. The Processing “… | Zmiana tego ustawienia nie wpływa na źródłowe dane, ani nie powoduje transformacji warstwy rastrowej. Można z niego skorzystać do nadpisania ustawień układu współrzędnych warstwy w tym projekcie, jeśli nie mogły być one rozpoznane lub jeśli zostały rozpoznane… | okno „Właściwości warstwy rastrowej” → grupa „Zastosowany układ współrzędnych (CRS)” | [qgsrasterlayerpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsrasterlayerpropertiesbase.ui) |
