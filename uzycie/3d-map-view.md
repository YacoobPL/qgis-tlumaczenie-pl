# 3D map view → widok mapy 3D

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 10 tekstów do poprawy).

Tekstów QGIS zawierających termin: **12** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\b3D[\s\-]*map[\s\-]*view(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| &3D Map Views | &Widoki 3D mapy | Okno główne QGIS → menu „Widok” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| %1 3D Map View | %1 widoków 3D mapy | okno „Zarządzanie widokami 3D mapy” (tekst ustawiany w kodzie) | [qgs3dviewsmanagerdialog.cpp](https://github.com/qgis/QGIS/blob/master/src/app/3d/qgs3dviewsmanagerdialog.cpp#L175) |
| New 3D Map View | Nowy widok 3D mapy | Okno główne QGIS → menu „Widok” → „Widoki 3D mapy” (także pasek narzędzi „Nawigacja mapy”) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| New 3D Map View | Nowy widok 3D mapy | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L13646) |
| Dock 3D Map View | Przypnij widok 3D | kod: klasa `Qgs3DMapCanvasWidget` | [qgs3dmapcanvaswidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/3d/qgs3dmapcanvaswidget.cpp#L552) |
| New &3D Map View | Nowy widok &3D mapy | Okno główne QGIS → menu „Widok” → „Widoki 3D mapy” (także pasek narzędzi „Nawigacja mapy”) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| 3D Map Views Manager | Zarządzanie widokami 3D mapy | okno „Zarządzanie widokami 3D mapy” | [qgs3dviewsmanagerdialog.ui](https://github.com/qgis/QGIS/blob/master/src/ui/3d/qgs3dviewsmanagerdialog.ui) |
| Manage 3D Map Views… | Zarządzaj widokami 3D mapy… | Okno główne QGIS → menu „Widok” → „Widoki 3D mapy” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Enter a unique 3D map view title | Wprowadź unikalną nazwę dla widoku 3D mapy | okno „Zarządzanie widokami 3D mapy” (tekst ustawiany w kodzie) | [qgs3dviewsmanagerdialog.cpp](https://github.com/qgis/QGIS/blob/master/src/app/3d/qgs3dviewsmanagerdialog.cpp#L176) |
| A 3D map view with this title already exists. | Widok mapy 3D o tym tytule już istnieje. | okno „Zarządzanie widokami 3D mapy” (tekst ustawiany w kodzie) | [qgs3dviewsmanagerdialog.cpp](https://github.com/qgis/QGIS/blob/master/src/app/3d/qgs3dviewsmanagerdialog.cpp#L179) |
| Vertical reference systems are supported for vector layers by: Elevation profiles Identify tool results 3D map views (when 3D view has a vertical reference system set) Other tools or plugins may ignore the vertical reference system, and care should be taken to… | Pionowe systemy odniesienia są obsługiwane dla warstw wektorowych przez: Przekroje wysokościowe Wyniki identyfikacji Widoki 3D mapy (kiedy w widoku 3D ustawiony jest pionowy system odniesienia) Inne narzędzia lub wtyczki mogą ignorować pionowy system odniesien… | okno „Wysokościowe właściwości wektora” → grupa „Pionowy system odniesienia” | [qgsvectorelevationpropertieswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsvectorelevationpropertieswidgetbase.ui) |
| Vertical reference systems are supported for point cloud layers by: Elevation profiles Identify tool results 3D map views (when 3D view has a vertical reference system set) Other tools or plugins may ignore the vertical reference system, and care should be tak… | Pionowe systemy odniesienia są obsługiwane dla chmury punktów przez: Przekroje wysokościowe Wyniki identyfikacji Widoki 3D mapy (kiedy w widoku 3D ustawiony jest pionowy system odniesienia) Inne narzędzia lub wtyczki mogą ignorować pionowy system odniesienia,… | okno „Właściwości wysokości chmury punktów” → grupa „Pionowy system odniesienia” | [qgspointcloudelevationpropertieswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/pointcloud/qgspointcloudelevationpropertieswidgetbase.ui) |
