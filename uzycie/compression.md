# compression → kompresja

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **16** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bcompression(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Compression | Kompresja | kod: klasa `QgsGdalProvider` | [qgsgdalprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/core/providers/gdal/qgsgdalprovider.cpp#L603) |
| No Compression | bez kompresji | kod: klasa `QgsRasterFormatSaveOptionsWidget` | [qgsrasterformatsaveoptionswidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgsrasterformatsaveoptionswidget.cpp#L71) |
| Low Compression | niski poziom kompresji | kod: klasa `QgsRasterFormatSaveOptionsWidget` | [qgsrasterformatsaveoptionswidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgsrasterformatsaveoptionswidget.cpp#L72) |
| High Compression | wysoki poziom kompresji | kod: klasa `QgsRasterFormatSaveOptionsWidget` | [qgsrasterformatsaveoptionswidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgsrasterformatsaveoptionswidget.cpp#L73) |
| JPEG Compression | kompresja JPEG | kod: klasa `QgsRasterFormatSaveOptionsWidget` | [qgsrasterformatsaveoptionswidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgsrasterformatsaveoptionswidget.cpp#L74) |
| Image compression | Kompresja obrazu | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmlayoutatlastopdf.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmlayoutatlastopdf.cpp#L110) |
| Image compression | Kompresja obrazu | okno „Opcje eksportu PDF” → grupa „Opcje eksportu” | [qgspdfexportoptions.ui](https://github.com/qgis/QGIS/blob/master/src/ui/layout/qgspdfexportoptions.ui) |
| Compression level. | Poziom kompresji. | kod programu (bez przypisanej klasy) | [qgsvectorfilewriter.cpp](https://github.com/qgis/QGIS/blob/master/src/core/qgsvectorfilewriter.cpp#L2645) |
| Compression method. | Metoda kompresji. | kod programu (bez przypisanej klasy) | [qgsvectorfilewriter.cpp](https://github.com/qgis/QGIS/blob/master/src/core/qgsvectorfilewriter.cpp#L1112) |
| Switch the compression off | Wyłącz kompresję danych | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Quality factor (1 = highest quality, lowest compression) | Współczynnik jakości (1 = najwyższa jakość, najmniejsza kompresja) | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Compression level of PNG file (0 = none, 1 = fastest, 9 = best) | Poziom kompresji pliku PNG (0 = brak, 1 = najszybsza, 9 = najlepsza) | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| The raster creation options for the output raster. These options control things like colorimetry, compression, etc. | Ustawienia tworzenia rastra wynikowego. Określają między innymi kolorymetrię i kompresję. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmflowconnectivity.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmflowconnectivity.cpp#L96) |
| Building internal pyramid overviews is not supported on raster layers with JPEG compression and your current libtiff library. | Budowa wewnętrznego podglądu piramidy nie jest obsługiwana przez warstwy rastrowe JPEG z kompresją ani aktualną bibliotekę libtiff. | okno „Właściwości warstwy rastrowej” (tekst ustawiany w kodzie) | [qgsrasterlayerproperties.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/raster/qgsrasterlayerproperties.cpp#L1042) |
| column_name1[,column_name2, …] A list of (String) columns that must be compressed with ZLib DEFLATE algorithm. This might be beneficial for databases that have big string blobs. However, use with care, since the value of such columns will be seen as compressed… | column_name1[,column_name2, …] Lista kolumn tekstowych (String), które mają być kompresowane algorytmem ZLib DEFLATE. Może to być korzystne w przypadku baz danych zawierających duże bloby tekstowe. Należy jednak zachować ostrożność, ponieważ inne narzędzia SQL… | kod programu (bez przypisanej klasy) | [qgsvectorfilewriter.cpp](https://github.com/qgis/QGIS/blob/master/src/core/qgsvectorfilewriter.cpp#L2183) |
| column_name1[,column_name2, …] A list of (String) columns that must be compressed with ZLib DEFLATE algorithm. This might be beneficial for databases that have big string blobs. However, use with care, since the value of such columns will be seen as compressed… | column_name1[,column_name2, …] Lista kolumn tekstowych (String), które mają być kompresowane algorytmem ZLib DEFLATE. Może to być korzystne w przypadku baz danych zawierających duże bloby tekstowe. Należy jednak zachować ostrożność, ponieważ inne narzędzia SQL… | kod programu (bez przypisanej klasy) | [qgsvectorfilewriter.cpp](https://github.com/qgis/QGIS/blob/master/src/core/qgsvectorfilewriter.cpp#L2286) |
