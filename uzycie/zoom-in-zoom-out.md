# zoom in / zoom out → Powiększ / Pomniejsz

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 10 tekstów do poprawy).

Tekstów QGIS zawierających termin: **21** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bzoom[\s\-]*in(?:s|es|ed|d|ing)?\b|\bzoom[\s\-]*out(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Zoom In | Powiększ | Okno główne QGIS → menu „Widok” (także pasek narzędzi „Nawigacja mapy”) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Zoom In | Powiększ | panel `Q3DNavigationWidget` | [3dnavigationwidget.ui](https://github.com/qgis/QGIS/blob/master/src/ui/3d/3dnavigationwidget.ui) |
| Zoom In | Powiększ | okno „Georeferencer” → menu „Widok” (także pasek narzędzi „Widok”) | [qgsgeorefpluginguibase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgsgeorefpluginguibase.ui) |
| Zoom in | Powiększ | okno układu wydruku → menu „Widok” (także pasek narzędzi „Nawigacja”) | [qgslayoutdesignerbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/layout/qgslayoutdesignerbase.ui) |
| Zoom In | Powiększ | okno projektanta modeli Processing → menu „Widok” (także pasek narzędzi „Nawigacja”) | [qgsmodeldesignerdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/processing/models/qgsmodeldesignerdialogbase.ui) |
| Zoom in | Powiększ | okno projektanta modeli Processing → menu „Widok” (także pasek narzędzi „Nawigacja”) | [qgsmodeldesignerdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/processing/models/qgsmodeldesignerdialogbase.ui) |
| Zoom Out | Pomniejsz | Okno główne QGIS → menu „Widok” (także pasek narzędzi „Nawigacja mapy”) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Zoom Out | Pomniejsz | panel `Q3DNavigationWidget` | [3dnavigationwidget.ui](https://github.com/qgis/QGIS/blob/master/src/ui/3d/3dnavigationwidget.ui) |
| Zoom Out | Pomniejsz | okno „Georeferencer” → menu „Widok” (także pasek narzędzi „Widok”) | [qgsgeorefpluginguibase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgsgeorefpluginguibase.ui) |
| Zoom out | Pomniejsz | okno układu wydruku → menu „Widok” (także pasek narzędzi „Nawigacja”) | [qgslayoutdesignerbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/layout/qgslayoutdesignerbase.ui) |
| Zoom Out | Pomniejsz | okno projektanta modeli Processing → menu „Widok” (także pasek narzędzi „Nawigacja”) | [qgsmodeldesignerdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/processing/models/qgsmodeldesignerdialogbase.ui) |
| Zoom out | Pomniejsz | okno projektanta modeli Processing → menu „Widok” (także pasek narzędzi „Nawigacja”) | [qgsmodeldesignerdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/processing/models/qgsmodeldesignerdialogbase.ui) |
| Can Zoom In | Może być powiększane | kod: klasa `QgsWmsProvider` | [qgswmsprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wms/qgswmsprovider.cpp#L2528) |
| Zoom in to canvas | Przybliż do widoku mapy | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L1842) |
| Zoom out of canvas | Oddal od widoku mapy | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L1854) |
| Zoom in (secondary) | Przybliż (drugi) | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L1861) |
| Zoom in to fetch all data. | Przybliż by pobrać wszystkie dane. | kod programu (bez przypisanej klasy) | [qgsbackgroundcachedshareddata.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wfs/qgsbackgroundcachedshareddata.cpp#L864) |
| Zoom in to canvas (secondary) | Przybliż do widoku mapy (drugi) | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L1848) |
| Lock the scale to use magnifier to zoom in or out. | Zablokuj skalę, aby użyć funkcji powiększenia do zbliżenia i oddalenia widoku. | kod: klasa `QgsStatusBarMagnifierWidget` | [qgsstatusbarmagnifierwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsstatusbarmagnifierwidget.cpp#L68) |
| Layer extent reported by the server is not correct. You may need to zoom on layer and then zoom out to see all features | Zasięg warstwy rozgłaszany przez serwer jest nieprawidłowy. Może być konieczne ponowne zbliżenie i oddalenie warstwy aby zobaczyć wszystkie obiekty | kod programu (bez przypisanej klasy) | [qgsbackgroundcachedshareddata.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wfs/qgsbackgroundcachedshareddata.cpp#L808) |
| You may want to check the 'Only request features overlapping the view extent' option to be able to zoom in to fetch all data. | Możesz zaznaczyć opcję 'Żądaj tylko obiektów pokrywających się z zasięgiem widoku', aby móc powiększyć i pobrać wszystkie dane. | kod programu (bez przypisanej klasy) | [qgsbackgroundcachedshareddata.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wfs/qgsbackgroundcachedshareddata.cpp#L866) |
