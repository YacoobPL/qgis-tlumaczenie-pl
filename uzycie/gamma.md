# gamma → gamma; współczynnik gamma

Status: **do potwierdzenia**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **9** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bgamma(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Gamma | Gamma | okno „Właściwości warstwy rastrowej” → grupa „Wyświetlanie warstwy” | [qgsrasterlayerpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsrasterlayerpropertiesbase.ui) |
| Gamma | Gamma | panel `QgsRendererRasterPropsWidgetBase` → grupa „Wyświetlanie warstwy” | [qgsrendererrasterpropswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsrendererrasterpropswidgetbase.ui) |
| Decrease Gamma | Zmniejsz współczynnik gamma | Okno główne QGIS → pasek narzędzi „Raster” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Increase Gamma | Zwiększ współczynnik gamma | Okno główne QGIS → pasek narzędzi „Raster” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| raster,create,random,gamma | raster,create,random,gamma | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmrandomraster.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmrandomraster.cpp#L689) |
| Create random raster layer (gamma distribution) | Tworzenie losowej warstwy rastrowej (rozkład gamma) | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmrandomraster.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmrandomraster.cpp#L684) |
| To change gamma, you need to have a raster layer selected. | Aby zmienić współczynnik gamma, musisz wybrać warstwę rastrową. | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L13102) |
| Generates a raster layer for a given extent and cell size filled with gamma distributed random values. | Generuje warstwę rastrową o zadanym zasięgu i rozmiarze komórki, wypełnioną losowymi wartościami o rozkładzie gamma. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmrandomraster.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmrandomraster.cpp#L706) |
| This algorithm generates a raster layer for a given extent and cell size filled with gamma distributed random values. By default, the values will be chosen given an alpha and beta value of 1.0. This can be overridden by using the advanced parameter for alpha a… | Algorytm tworzy warstwę rastrową o podanym zakresie i rozmiarze komórki wypełnioną losowymi wartościami o rozkładzie gamma. Domyślnie wartości będą wybierane przy wartości alfa i beta równej 1,0. Można to zmienić za pomocą parametru zaawansowanego dla alfa i b… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmrandomraster.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmrandomraster.cpp#L694) |
