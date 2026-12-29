# water (point class 9) → woda

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **17** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bwater(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Water | Woda | kod programu (bez przypisanej klasy) | [qgspointclouddataprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/core/pointcloud/qgspointclouddataprovider.cpp#L128) |
| Water level | Poziom wód | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Inland Waters | Wody wewnętrzne | kod: klasa `QgsMetadataWidget` | [qgsmetadatawidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgsmetadatawidget.cpp#L54) |
| Water depth [m] | Głębokość wody [m] | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Water discharge [m3/s] | Przepływ wody [m3/s] | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Water diffusion constant | Stała dyfuzji wody | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Threshold water depth [m] | Próg głębokości wody [m] | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Water sources and sinks in [m^3/s] | Źródła i ujścia wody w [m^3/s] | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Name of the water depth raster map [m] | Nazwa mapy rastrowej głębokości wody [m] | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Weighting factor for water flow velocity vector | Współczynnik wagowy wektora prędkości przepływu wody | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Allow only horizontal and vertical flow of water | Zezwól na przepływ wody tylko w kierunku poziomym i pionowym | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Value of water availability raster map [0.0-1.0] | Wartość mapy rastrowej dostępności wody [0.0-1.0] | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Water level (head) of the river with leakage connection in [m] | Poziom wody (wysokość hydrauliczna) w rzece z połączeniem filtracyjnym w [m] | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| fill,filter,slope,dsm,dtm,terrain,water,shed,basin,direction,flow | fill,filter,slope,dsm,dtm,terrain,water,shed,basin,direction,flow | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmfillsinkswangliu.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmfillsinkswangliu.cpp#L42) |
| Concentration sources and sinks bounded to a water source or sink in [kg/s] | Źródła i odbiorniki substancji rozpuszczonej powiązane ze źródłem lub odbiornikiem wody w [kg/s] | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| This algorithm calculates the upslope contributing area (catchment) for a single target coordinate point on a Digital Elevation Model (DEM). Each output raster cell value represents the percentage (0% to 100%) of surface flow originating at that cell that drai… | Algorytm oblicza obszar zasilania (zlewnię) dla pojedynczego punktu docelowego o określonych współrzędnych na podstawie numerycznego modelu terenu (NMT). Wartość każdej komórki rastra wynikowego reprezentuje procentowy udział (od 0% do 100%) spływu powierzchni… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmupslopearea.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmupslopearea.cpp#L765) |
| This algorithm calculates the combined upslope contributing area (catchments) for all target point locations provided in an input vector layer. Each output raster cell value represents the percentage (0% to 100%) of surface flow originating at that cell that r… | Algorytm oblicza łączny obszar zasilania (zlewnie) dla wszystkich punktów docelowych znajdujących się w wejściowej warstwie wektorowej. Wartość każdej komórki rastra wynikowego reprezentuje procentowy udział (od 0% do 100%) spływu powierzchniowego pochodzącego… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmupslopearea.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmupslopearea.cpp#L839) |
