# layer options → opcje warstwy (lco)

Status: **do potwierdzenia**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **4** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\blayer[\s\-]*options(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Layer Options | Opcje warstwy | okno „Zapisz warstwę wektorową jako” | [qgsvectorlayersaveasdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsvectorlayersaveasdialogbase.ui) |
| v.out.ogr output layer options (lco) | Opcje warstwy wyjściowej (lco) v.out.ogr | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| GDAL layer options (separate individual options with semicolons) | Opcje warstwy GDAL (oddziel poszczególne opcje średnikami) | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmsavefeatures.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmsavefeatures.cpp#L85) |
| This algorithm saves vector features to a specified file dataset. For dataset formats supporting layers, an optional layer name parameter can be used to specify a custom string. Optional GDAL-defined dataset and layer options can be specified. For more informa… | Algorytm zapisuje obiekty wektorowe do określonego pliku danych. W przypadku formatów danych obsługujących warstwy, do określenia niestandardowego ciągu można użyć opcjonalnego parametru nazwy warstwy. Można określić opcjonalny zestaw danych i opcje warstwy zd… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmsavefeatures.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmsavefeatures.cpp#L56) |
