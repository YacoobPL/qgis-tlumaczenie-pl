# playback / loop → odtwarzanie / powtarzaj w pętli

Status: **do dyskusji**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **20** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bplayback(?:s|es|ed|d|ing)?\b|\bloop(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Loop | Powtarzaj w pętli | panel `Animation3DWidget` | [animation3dwidget.ui](https://github.com/qgis/QGIS/blob/master/src/ui/3d/animation3dwidget.ui) |
| Loop | Powtarzaj w pętli | okno „QgsDockWidget” | [qgstemporalcontrollerwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgstemporalcontrollerwidgetbase.ui) |
| Playback controller | Sterowanie odtwarzaniem | okno „Sterowanie odtwarzaniem” | [qgsplaybackcontrollerwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsplaybackcontrollerwidgetbase.ui) |
| Disable loop support | Wyłącz obsługę pętli | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Redirect loop detected: %1 | Wykryto pętlę przekierowań: %1 | kod: klasa `QgsWmsCapabilitiesDownload` | [qgswmscapabilities.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wms/qgswmscapabilities.cpp#L2698) |
| Redirect loop detected: %1 | Wykryto pętlę przekierowania: %1 | kod: klasa `QgsBaseNetworkRequest` | [qgsbasenetworkrequest.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wfs/qgsbasenetworkrequest.cpp#L639) |
| Redirect loop detected: %1 | Wykryto pętlę przekierowania: %1 | kod: klasa `QgsBlockingNetworkRequest` | [qgsblockingnetworkrequest.cpp](https://github.com/qgis/QGIS/blob/master/src/core/network/qgsblockingnetworkrequest.cpp#L383) |
| Redirect loop detected: %1 | Wykryto pętlę przekierowania: %1 | kod: klasa `QgsWmsLegendDownloadHandler` | [qgswmsprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wms/qgswmsprovider.cpp#L5308) |
| Line loops in are not supported | Pętle linii nie są obsługiwane | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmgltftovector.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmgltftovector.cpp#L419) |
| 0x%1: %2 instead of %3 loops found | 0x%1: znaleziono %2 pętli zamiast %3 | kod: klasa `QgsDwgImporter` | [qgsdwgimporter.cpp](https://github.com/qgis/QGIS/blob/master/src/app/dwg/qgsdwgimporter.cpp#L2534) |
| Frame time step during animation playback | Krok czasowy klatki podczas odtwarzania animacji | Kreator wyrażeń (lista funkcji i ich pomoc) | [qgsexpression.cpp](https://github.com/qgis/QGIS/blob/master/src/core/expression/qgsexpression.cpp#L875) |
| Line loops in tiled scenes are not supported | Pętle linii w scenach kafelkowanych nie są obsługiwane | kod programu (bez przypisanej klasy) | [qgstiledscenelayerrenderer.cpp](https://github.com/qgis/QGIS/blob/master/src/core/tiledscene/qgstiledscenelayerrenderer.cpp#L609) |
| Current frame number during animation playback | Numer bieżącej klatki podczas odtwarzania animacji | Kreator wyrażeń (lista funkcji i ich pomoc) | [qgsexpression.cpp](https://github.com/qgis/QGIS/blob/master/src/core/expression/qgsexpression.cpp#L873) |
| Number of frames per second during animation playback | Liczba klatek na sekundę podczas odtwarzania animacji | Kreator wyrażeń (lista funkcji i ich pomoc) | [qgsexpression.cpp](https://github.com/qgis/QGIS/blob/master/src/core/expression/qgsexpression.cpp#L872) |
| Repeat the starting coordinate at the end to close a loop | Powtórz współrzędną początkową na końcu, aby zamknąć pętlę | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Unit value of the frame time step during animation playback | Wartość jednostki kroku czasowego klatki podczas odtwarzania animacji | Kreator wyrażeń (lista funkcji i ich pomoc) | [qgsexpression.cpp](https://github.com/qgis/QGIS/blob/master/src/core/expression/qgsexpression.cpp#L876) |
| Scripts containing for loops cannot be converted to QGIS expressions. | Skryptów zawierających pętle for nie można przekonwertować na wyrażenia QGIS. | kod programu (bez przypisanej klasy) | [qgsesriarcadeconverter.cpp](https://github.com/qgis/QGIS/blob/master/src/core/providers/arcgis/qgsesriarcadeconverter.cpp#L940) |
| Scripts containing while loops cannot be converted to QGIS expressions. | Skryptów zawierających pętle while nie można przekonwertować na wyrażenia QGIS. | kod programu (bez przypisanej klasy) | [qgsesriarcadeconverter.cpp](https://github.com/qgis/QGIS/blob/master/src/core/providers/arcgis/qgsesriarcadeconverter.cpp#L952) |
| String representation of the frame time step unit during animation playback | Tekstowa reprezentacja jednostki kroku czasowego klatki podczas odtwarzania animacji | Kreator wyrażeń (lista funkcji i ich pomoc) | [qgsexpression.cpp](https://github.com/qgis/QGIS/blob/master/src/core/expression/qgsexpression.cpp#L877) |
| Use this number of time loops if the CFL flag is off. The timestep will become dt/loops. | Użyj tej liczby pętli czasowych, jeśli flaga CFL jest wyłączona. Krok czasowy będzie wynosić dt/loops. | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
