# tiled scene → scena kafelkowa

Status: **do dyskusji**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **15** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\btiled[\s\-]*scene(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Tiled Scene | Scena kafelkowa | kod programu (bez przypisanej klasy) | [qgsmaplayerutils.cpp](https://github.com/qgis/QGIS/blob/master/src/core/qgsmaplayerutils.cpp#L251) |
| Tiled Scene | Scena kafelkowa | Kreator wyrażeń (lista funkcji i ich pomoc) | [qgsexpressionfunction.cpp](https://github.com/qgis/QGIS/blob/master/src/core/expression/qgsexpressionfunction.cpp#L7466) |
| Tiled scene dataset | Zbiór danych sceny kafelkowej | panel `QgsTiledSceneSourceSelectBase` → grupa „Źródło” | [qgstiledscenesourceselectbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgstiledscenesourceselectbase.ui) |
| Tiled Scene Connection | Połączenie sceny kafelkowej | okno „Połączenie sceny kafelkowej” | [qgstiledsceneconnectiondialog.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgstiledsceneconnectiondialog.ui) |
| Create tiled scene providers | Utwórz dostawców scen kafelkowych | kod programu (bez przypisanej klasy) | [qgsproviderregistry.cpp](https://github.com/qgis/QGIS/blob/master/src/core/providers/qgsproviderregistry.cpp#L240) |
| Tiled Scene Elevation Properties | Właściwości wysokościowe sceny kafelkowej | okno „Właściwości wysokościowe sceny kafelkowej” | [qgstiledsceneelevationpropertieswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/tiledscene/qgstiledsceneelevationpropertieswidgetbase.ui) |
| Setup tiled scene renderer registry | Inicjalizacja rejestru modułów renderujących sceny kafelkowe | kod: klasa `QgsApplication` | [qgsapplication.cpp](https://github.com/qgis/QGIS/blob/master/src/core/qgsapplication.cpp#L2924) |
| Line loops in tiled scenes are not supported | Pętle linii w scenach kafelkowanych nie są obsługiwane | kod programu (bez przypisanej klasy) | [qgstiledscenelayerrenderer.cpp](https://github.com/qgis/QGIS/blob/master/src/core/tiledscene/qgstiledscenelayerrenderer.cpp#L609) |
| Line strips in tiled scenes are not supported | Paski linii w scenach kafelkowanych nie są obsługiwane | kod programu (bez przypisanej klasy) | [qgstiledscenelayerrenderer.cpp](https://github.com/qgis/QGIS/blob/master/src/core/tiledscene/qgstiledscenelayerrenderer.cpp#L617) |
| Packaging tiled scene layers is not supported. | Pakietowanie warstw scen kafelkowych nie jest obsługiwane. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmpackage.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmpackage.cpp#L427) |
| Point objects in tiled scenes are not supported | Obiekty punktowe w scenach kafelkowanych nie są obsługiwane | kod programu (bez przypisanej klasy) | [qgstiledscenelayerrenderer.cpp](https://github.com/qgis/QGIS/blob/master/src/core/tiledscene/qgstiledscenelayerrenderer.cpp#L601) |
| Triangular fans in tiled scenes are not supported | Wachlarze trójkątów w scenach kafelkowanych nie są obsługiwane | kod programu (bez przypisanej klasy) | [qgstiledscenelayerrenderer.cpp](https://github.com/qgis/QGIS/blob/master/src/core/tiledscene/qgstiledscenelayerrenderer.cpp#L633) |
| Primitive type %1 in tiled scenes are not supported | Prymitywy typu %1 w scenach kafelkowanych nie są obsługiwane | kod programu (bez przypisanej klasy) | [qgstiledscenelayerrenderer.cpp](https://github.com/qgis/QGIS/blob/master/src/core/tiledscene/qgstiledscenelayerrenderer.cpp#L641) |
| Triangular strips in tiled scenes are not supported | Paski trójkątów w scenach kafelkowanych nie są obsługiwane | kod programu (bez przypisanej klasy) | [qgstiledscenelayerrenderer.cpp](https://github.com/qgis/QGIS/blob/master/src/core/tiledscene/qgstiledscenelayerrenderer.cpp#L625) |
| Elevation scaling and offset can be used to manually correct elevation values in the tiled scene at render time. The scale is applied to the tiled scene elevation values before adding the offset. | W celu korekty wysokości sceny kafelkowej podczas renderowania wykorzystaj skalowanie i przesunięcie wysokości. Skalowanie odbywa się przed zastosowaniem przesunięcia. | okno „Właściwości wysokościowe sceny kafelkowej” → grupa „Wysokość” | [qgstiledsceneelevationpropertieswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/tiledscene/qgstiledsceneelevationpropertieswidgetbase.ui) |
