# stretch → Rozciągnięcie (kontrastu/histogramu)

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **34** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bstretch(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Stretch | Rozciągnij | okno „Opcje obrazu” (tekst ustawiany w kodzie) | [qgslayoutpicturewidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/layout/qgslayoutpicturewidget.cpp#L56) |
| Stretch | rozciągnij | okno „Ustawienia etykietowania warstw” | [qgstextformatwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgstextformatwidgetbase.ui) |
| No Stretch | bez rozciągania | okno „Opcje renderowania rastrowego” (tekst ustawiany w kodzie) | [qgsrasterrenderingoptions.cpp](https://github.com/qgis/QGIS/blob/master/src/app/options/qgsrasterrenderingoptions.cpp#L120) |
| Vertical stretch | Rozciągnięcie w pionie | panel `QgsAttributeFormContainerEdit` → grupa „Rozmiar” | [qgsattributeformcontaineredit.ui](https://github.com/qgis/QGIS/blob/master/src/ui/attributeformconfig/qgsattributeformcontaineredit.ui) |
| Vertical stretch | Rozciągnięcie w pionie | okno „QgsCollapsibleGroupBox” → grupa „Wygląd widżetu” → grupa „Rozmiar” | [qgsattributewidgeteditgroupbox.ui](https://github.com/qgis/QGIS/blob/master/src/ui/attributeformconfig/qgsattributewidgeteditgroupbox.ui) |
| Stretch to MinMax | rozciągnij do min/max | kod: klasa `QgsMultiBandColorRendererWidget` | [qgsmultibandcolorrendererwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/raster/qgsmultibandcolorrendererwidget.cpp#L76) |
| Stretch to MinMax | rozciągnij do min/max | kod: klasa `QgsPointCloud3DSymbolWidget` | [qgspointcloud3dsymbolwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/3d/qgspointcloud3dsymbolwidget.cpp#L80) |
| Stretch to MinMax | rozciągnij do min/max | kod: klasa `QgsPointCloudRgbRendererWidget` | [qgspointcloudrgbrendererwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/pointcloud/qgspointcloudrgbrendererwidget.cpp#L51) |
| Stretch to MinMax | rozciągnij do min/max | okno „Opcje renderowania rastrowego” (tekst ustawiany w kodzie) | [qgsrasterrenderingoptions.cpp](https://github.com/qgis/QGIS/blob/master/src/app/options/qgsrasterrenderingoptions.cpp#L121) |
| Stretch to MinMax | rozciągnij do min/max | kod: klasa `QgsSingleBandGrayRendererWidget` | [qgssinglebandgrayrendererwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/raster/qgssinglebandgrayrendererwidget.cpp#L73) |
| Horizontal stretch | Rozciągnięcie w poziomie | panel `QgsAttributeFormContainerEdit` → grupa „Rozmiar” | [qgsattributeformcontaineredit.ui](https://github.com/qgis/QGIS/blob/master/src/ui/attributeformconfig/qgsattributeformcontaineredit.ui) |
| Horizontal stretch | Rozciągnięcie w poziomie | okno „QgsCollapsibleGroupBox” → grupa „Wygląd widżetu” → grupa „Rozmiar” | [qgsattributewidgeteditgroupbox.ui](https://github.com/qgis/QGIS/blob/master/src/ui/attributeformconfig/qgsattributewidgeteditgroupbox.ui) |
| Font stretch factor | Współczynnik rozciągania czcionki | kod programu (bez przypisanej klasy) | [qgspallabeling.cpp](https://github.com/qgis/QGIS/blob/master/src/core/labeling/qgspallabeling.cpp#L146) |
| Stretch Word Spacing | Rozciągnij odstępy między wyrazami | okno „Ustawienia etykietowania warstw” (tekst ustawiany w kodzie) | [qgstextformatwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgstextformatwidget.cpp#L387) |
| Full Histogram Stretch | Pełne wzmocnienie kontrastu | Okno główne QGIS → pasek narzędzi „Raster” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Full Histogram Stretch | Rozciągnij histogram dla całego rastra | okno „Georeferencer” → pasek narzędzi „Histogram” | [qgsgeorefpluginguibase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgsgeorefpluginguibase.ui) |
| Local Histogram Stretch | Wzmocnij kontrast do zasięgu widoku | Okno główne QGIS → pasek narzędzi „Raster” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Local Histogram Stretch | Rozciągnij histogram dla bieżącego zasięgu | okno „Georeferencer” → pasek narzędzi „Histogram” | [qgsgeorefpluginguibase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgsgeorefpluginguibase.ui) |
| Stretch Character Spacing | Rozciągnij odstępy między znakami | okno „Ustawienia etykietowania warstw” (tekst ustawiany w kodzie) | [qgstextformatwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgstextformatwidget.cpp#L388) |
| Stretch and Clip to MinMax | rozciągnij i przytnij do min/max | kod: klasa `QgsMultiBandColorRendererWidget` | [qgsmultibandcolorrendererwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/raster/qgsmultibandcolorrendererwidget.cpp#L77) |
| Stretch and Clip to MinMax | rozciągnij i przytnij do min/max | kod: klasa `QgsPointCloud3DSymbolWidget` | [qgspointcloud3dsymbolwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/3d/qgspointcloud3dsymbolwidget.cpp#L81) |
| Stretch and Clip to MinMax | rozciągnij i przytnij do min/max | kod: klasa `QgsPointCloudRgbRendererWidget` | [qgspointcloudrgbrendererwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/pointcloud/qgspointcloudrgbrendererwidget.cpp#L52) |
| Stretch and Clip to MinMax | rozciągnij i przytnij do min/max | okno „Opcje renderowania rastrowego” (tekst ustawiany w kodzie) | [qgsrasterrenderingoptions.cpp](https://github.com/qgis/QGIS/blob/master/src/app/options/qgsrasterrenderingoptions.cpp#L122) |
| Stretch and Clip to MinMax | rozciągnij i przytnij do min/max | kod: klasa `QgsSingleBandGrayRendererWidget` | [qgssinglebandgrayrendererwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/raster/qgssinglebandgrayrendererwidget.cpp#L74) |
| Local Cumulative Cut Stretch | Wzmocnij kontrast (z odcięciem) do zasięgu widoku | Okno główne QGIS → pasek narzędzi „Raster” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| &Stretch Using Current Extent | Wzmocnij &kontrast do zasięgu widoku | kod: klasa `QgsAppLayerTreeViewMenuProvider` | [qgsapplayertreeviewmenuprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsapplayertreeviewmenuprovider.cpp#L235) |
| Stretch Histogram to Full Dataset | Wzmocnij kontrast do pełnego zakresu danych | Okno główne QGIS → pasek narzędzi „Raster” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Full Dataset Cumulative Cut Stretch | Wzmocnij kontrast (z odcięciem) do pełnego zakresu danych | Okno główne QGIS → pasek narzędzi „Raster” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Stretch histogram of active raster to view extents | Wzmocnij kontrast do zasięgu widoku | Okno główne QGIS → pasek narzędzi „Raster” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| To perform a full histogram stretch, you need to have a raster layer selected. | Aby wykonać pełne rozciągnięcie kontrastu, należy wybrać warstwę rastrową. | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L12982) |
| Stretches (or shrinks) word spacing so that the curved label fits the whole line. | Rozciąga (lub ścieśnia) odstępy między wyrazami, tak aby etykieta zakrzywiona zajmowała całą linię. | okno „Ustawienia etykietowania warstw” (tekst ustawiany w kodzie) | [qgstextformatwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgstextformatwidget.cpp#L2194) |
| Cumulative cut stretch using full dataset extent, default limits and estimated values. | Wzmocnij kontrast (z odcięciem) do pełnego zakresu danych | Okno główne QGIS → pasek narzędzi „Raster” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Stretches (or shrinks) character spacing so that the curved label fits the whole line. | Rozciąga (lub ścieśnia) odstępy między znakami, tak aby etykieta zakrzywiona zajmowała całą linię. | okno „Ustawienia etykietowania warstw” (tekst ustawiany w kodzie) | [qgstextformatwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgstextformatwidget.cpp#L2190) |
| Local cumulative cut stretch using current extent, default limits and estimated values. | Wzmocnij kontrast (z odcięciem) do zasięgu widoku | Okno główne QGIS → pasek narzędzi „Raster” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
