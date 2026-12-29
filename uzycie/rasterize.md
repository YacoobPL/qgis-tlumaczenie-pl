# rasterize → rasteryzacja (rzecz.); Rasteryzuj (polecenie)

Status: **do dyskusji**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **20** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\brasterize(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Rasterized | Wynik rasteryzacji | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Rasterized | Wynik rasteryzacji | kod: klasa `rasterize` | — |
| Rasterized | Wynik rasteryzacji | kod: klasa `rasterize_over` | — |
| Rasterized | Wynik rasteryzacji | kod: klasa `rasterize_over_fixed_value` | — |
| Rasterize map | Rasteryzuj mapę | okno „Zapisz mapę jako obraz” → grupa „Ustawienia zaawansowane” | [qgsmapsavedialog.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsmapsavedialog.ui) |
| Rasterize mesh dataset | Rasteryzuj zbiór danych siatki | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmexportmesh.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmexportmesh.cpp#L777) |
| Rasterize vector layer | Rasteryzacja warstwy wektorowej | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | — |
| Rasterize (vector to raster) | Rasteryzuj (wektor na raster) | kod: klasa `rasterize` | — |
| Rasterize (overwrite with attribute) | Rasteryzuj (nadpisz atrybutem) | kod: klasa `rasterize_over` | — |
| Raster layer with rasterized contours | Warstwa rastrowa z rasteryzowanymi warstwicami | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Rasterize (overwrite with fixed value) | Rasteryzuj (nadpisz wartością) | kod: klasa `rasterize_over_fixed_value` | — |
| Create surface from rasterized contours | Generuj topografię z rasteryzowanych warstwic | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| mesh,rasterize,raster,convert,grid,export,dataset | siatka,rasteryzuj,raster,konwertuj,siatka,eksport,zbiór danych | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmexportmesh.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmexportmesh.cpp#L782) |
| Surface generation program from rasterized contours. | Program do generowania powierzchni na podstawie zrasteryzowanych warstwic. | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Converts (rasterize) a vector layer into a raster layer. | Konwertuje (rasteryzuje) warstwę wektorową na warstwę rastrową. | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| If checked, exports from this layout will be rasterized. | Jeśli zaznaczone, zostanie użyty eksport rastrowy. | okno „Kompozycja” → grupa „Ustawienia eksportu” | [qgslayoutwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/layout/qgslayoutwidgetbase.ui) |
| If checked, the layout will always be kept as vector objects when exported to a compatible format, even if the appearance of the resultant file does not match the layouts settings. If unchecked, some elements in the layout may be rasterized in order to keep th… | Jeśli zaznaczone, układ wydruku będzie zawsze eksportowany jako obiekty wektorowe przy eksporcie do formatu obsługującego wektory, nawet jeśli wygląd będzie odbiegał od ustawień wydruku. Jeśli niezaznaczone, niektóre elementy wydruku mogą zostać zrastrowane w… | okno „Kompozycja” → grupa „Ustawienia eksportu” | [qgslayoutwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/layout/qgslayoutwidgetbase.ui) |
| If checked, the layout will always be kept as vector objects when exported to a compatible format, even if the appearance of the resultant file does not match the layouts settings. If unchecked, some elements in the layout may be rasterized in order to keep th… | Jeśli zaznaczone, układ wydruku będzie zawsze eksportowany jako obiekty wektorowe przy eksporcie do formatu obsługującego wektory, nawet jeśli wygląd będzie odbiegał od ustawień wydruku. Jeśli niezaznaczone, niektóre elementy wydruku mogą zostać zrastrowane w… | okno „Opcje eksportu PDF” → grupa „Opcje eksportu” | [qgspdfexportoptions.ui](https://github.com/qgis/QGIS/blob/master/src/ui/layout/qgspdfexportoptions.ui) |
| If checked, the layout will always be kept as vector objects when exported to a compatible format, even if the appearance of the resultant file does not match the layouts settings. If unchecked, some elements in the layout may be rasterized in order to keep th… | Jeśli zaznaczone, układ wydruku będzie zawsze eksportowany jako obiekty wektorowe przy eksporcie do formatu obsługującego wektory, nawet jeśli wygląd będzie odbiegał od ustawień wydruku. Jeśli niezaznaczone, niektóre elementy wydruku mogą zostać zrastrowane w… | okno „Opcje eksportu SVG” → grupa „Opcje eksportu” | [qgssvgexportoptions.ui](https://github.com/qgis/QGIS/blob/master/src/ui/layout/qgssvgexportoptions.ui) |
| This algorithm rasterizes map canvas content. A map theme can be selected to render a predetermined set of layers with a defined style for each layer. Alternatively, a set of layers can be selected if no map theme is set. If neither map theme nor layer is set,… | Algorytm rasteryzuje zawartość obszaru mapy. Możliwe jest wybranie motywu mapy w celu wyrenderowania wcześniej określonego zestawu warstw ze zdefiniowanym stylem dla każdej warstwy. Alternatywnie można wybrać zestaw warstw, jeśli nie ustawiono motywu mapy. Jeś… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmrasterize.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmrasterize.cpp#L96) |
