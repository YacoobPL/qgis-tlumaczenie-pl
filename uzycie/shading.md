# shading → cieniowanie

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **16** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bshading(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Shading | Cieniowanie | panel `Line3DSymbolWidget` | [line3dsymbolwidget.ui](https://github.com/qgis/QGIS/blob/master/src/ui/3d/line3dsymbolwidget.ui) |
| Shading | Cieniowanie | panel `Point3DSymbolWidget` | [point3dsymbolwidget.ui](https://github.com/qgis/QGIS/blob/master/src/ui/3d/point3dsymbolwidget.ui) |
| Shading | Cieniowanie | panel `Polygon3DSymbolWidget` | [polygon3dsymbolwidget.ui](https://github.com/qgis/QGIS/blob/master/src/ui/3d/polygon3dsymbolwidget.ui) |
| Shading Style | Styl cieniowania | panel `WidgetShapeburstFill` | [widget_shapeburstfill.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/widget_shapeburstfill.ui) |
| Terrain Shading | Cieniowanie terenu | okno „Konfiguruj renderowanie mapy 3D” | [map3dconfigwidget.ui](https://github.com/qgis/QGIS/blob/master/src/ui/3d/map3dconfigwidget.ui) |
| Combined shading | Cieniowanie złożone | kod: klasa `hillshade` | — |
| Shading Renderer | Renderer cieniowania | kod: klasa `QgsElevationShadingRendererSettingsWidgetFactory` | [qgselevationshadingrenderersettingswidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgselevationshadingrenderersettingswidget.cpp#L115) |
| Global Map Shading | Globalne cienowanie mapy | panel `QgsElevationShadingRendererSettingsWidget` | [qgselevationshadingrenderersettingswidget.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgselevationshadingrenderersettingswidget.ui) |
| Multidirectional shading | Cieniowanie wielokierunkowe | kod: klasa `hillshade` | — |
| Ignore rings in polygons while shading | ignoruj pierścienie w poligonach | panel `WidgetShapeburstFill` | [widget_shapeburstfill.ui](https://github.com/qgis/QGIS/blob/master/src/ui/symbollayer/widget_shapeburstfill.ui) |
| Adjusts how strong the added shading will be. Greater values mean stronger effect. | Określa siłę dodanego cieniowania. Większe wartości oznaczają silniejszy efekt. | panel `QgsElevationShadingRendererSettingsWidget` → grupa „Globalne cienowanie mapy” → grupa „Cieniowanie głębokości” | [qgselevationshadingrenderersettingswidget.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgselevationshadingrenderersettingswidget.ui) |
| Adjusts how strong the added shading will be. Greater values mean stronger effect. | Określa intensywność dodanego cieniowania. Większe wartości oznaczają silniejszy efekt. | okno „Ustawienia renderowania” → grupa „Eye-Dome Lighting” | [qgspointcloudrendererpropsdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/pointcloud/qgspointcloudrendererpropsdialogbase.ui) |
| The strength of the shading applied, bigger values means more pronounced and darker colors. | Siła zastosowanego cieniowania; większe wartości oznaczają wyraźniejsze i ciemniejsze kolory. | kod: klasa `QgsAmbientOcclusionSettingsWidget` | [qgsambientocclusionsettingswidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/3d/qgsambientocclusionsettingswidget.cpp#L25) |
| The shading of the layer is calculated according to the sun position (azimuth and elevation). | Cieniowanie warstwy jest obliczane zgodnie z pozycją słońca (azymut i wysokość). | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmhillshade.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmhillshade.cpp#L58) |
| Apply shading on the canvas following elevation of point cloud layers, mesh layers and raster layers if they represent elevation surface. | Zastosuj cieniowanie na obszarze mapy oparte na wysokości warstw chmury punktów, warstw siatki i warstw rastrowych, jeśli reprezentują one powierzchnię wysokości. | panel `QgsElevationShadingRendererSettingsWidget` → grupa „Globalne cienowanie mapy” | [qgselevationshadingrenderersettingswidget.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgselevationshadingrenderersettingswidget.ui) |
| Check options to enable shading for matching cells. Options lower in this list will take precedence over higher options. For example, if both &quot; First row &quot; and &quot; Odd rows &quot; are checked, the cells in the first row will be shaded using the co… | Zaznacz opcje by włączyć cieniowanie dla odpowiednich komórek. Im niżej na liście znajduje się dana opcja, tym wyższy ma priorytet. Np. jeśli zarówno &quot; Pierwszy wiersz &quot; i &quot; Wiersze nieparzyste &quot; są zaznaczone, komórki w pierwszym wierszu b… | okno „Kolory tła tabeli” | [qgslayouttablebackgroundstyles.ui](https://github.com/qgis/QGIS/blob/master/src/ui/layout/qgslayouttablebackgroundstyles.ui) |
