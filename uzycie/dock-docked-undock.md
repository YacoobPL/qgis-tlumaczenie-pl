# dock / docked / undock → zadokuj / zadokowany / oddokuj (odłącz)

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 12 tekstów do poprawy).

Tekstów QGIS zawierających termin: **24** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bdock(?:s|es|ed|d|ing)?\b|\bdocked(?:s|es|ed|d|ing)?\b|\bundock(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Dock | panelu dokowalnym | okno „Opcje” (tekst ustawiany w kodzie) | [qgsoptions.cpp](https://github.com/qgis/QGIS/blob/master/src/app/options/qgsoptions.cpp#L1231) |
| Docks | Panele | kod programu (bez przypisanej klasy) | [qgscustomization.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgscustomization.cpp#L734) |
| Undo dock | Dok cofania | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L1202) |
| A dock widget | Widżet w docku | kod: klasa `QgsDockWidgetPlugin` | [qgsdockwidgetplugin.cpp](https://github.com/qgis/QGIS/blob/master/src/customwidgets/qgsdockwidgetplugin.cpp#L75) |
| Statistics dock | Dok statystyk | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L1237) |
| User input dock | Dok wprowadzania danych przez użytkownika | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L1181) |
| Dock 2D Map View | Przypnij widok 2D | kod: klasa `QgsMapCanvasDockWidget` | [qgsmapcanvasdockwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsmapcanvasdockwidget.cpp#L257) |
| Dock 3D Map View | Przypnij widok 3D | kod: klasa `Qgs3DMapCanvasWidget` | [qgs3dmapcanvaswidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/3d/qgs3dmapcanvaswidget.cpp#L552) |
| Dock Code Editor | Przypnij edytor kodu | kod: klasa `QgsCodeEditorDockWidget` | [qgscodeeditordockwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/codeeditors/qgscodeeditordockwidget.cpp#L33) |
| Layer style dock | Dok stylu warstwy | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L1344) |
| Developer tools dock | Dok narzędzi programistycznych | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L1390) |
| Dock Attribute Table | Przypnij tabelę atrybutów | okno „Tabela atrybutów” (tekst ustawiany w kodzie) | [qgsattributetabledialog.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsattributetabledialog.cpp#L339) |
| Open layer styling dock | otwiera panel stylizacji warstw | okno „Opcje” → grupa „Legenda warstwy” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| Processing toolbox dock | Panel narzędzi przetwarzania | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L1229) |
| Advanced Digitizing Dock | Panel zaawansowanej digitalizacji | okno „Georeferencer” → pasek narzędzi „Edytuj” | [qgsgeorefpluginguibase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgsgeorefpluginguibase.ui) |
| Dock Elevation Profile View | Przypnij panel przekroju wysokościowego | kod: klasa `QgsElevationProfileWidget` | [qgselevationprofilewidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/elevation/qgselevationprofilewidget.cpp#L552) |
| Show Advanced Digitizing Dock | Pokaż panel zaawansowanej digitalizacji | okno „Georeferencer” → pasek narzędzi „Edytuj” | [qgsgeorefpluginguibase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgsgeorefpluginguibase.ui) |
| Show Georeferencer window docked | Wyświetl Georeferencer jako panel | okno „Konfiguracja georeferencji” | [qgsgeorefconfigdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgsgeorefconfigdialogbase.ui) |
| Open attribute table as docked window | Otwórz tabelę atrybutów jako zadokowane okno | okno „Opcje” → grupa „Tabela atrybutów i atrybuty obiektów” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| Minimizes the active window to the dock | Minimalizuje aktywne okno | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L3232) |
| Scan for valid items in the browser dock | Przeszukując dysk w panelu przeglądarki | okno „Opcje” → grupa „Obsługa źródeł danych” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| Remember attribute tables windows and docks between sessions | Zapisz stan tabeli atrybutów oraz paneli między sesjami | okno „Właściwości projektu” → grupa „Ustawienia główne” | [qgsprojectpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsprojectpropertiesbase.ui) |
| Scan for contents of compressed files (.zip) in browser dock | Szukaj w plikach skompresowanych (.zip) w panelu przeglądarki | okno „Opcje” → grupa „Obsługa źródeł danych” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| Automatically refresh directories in browser dock when their contents change | Automatycznie odświeżaj katalogi w przeglądarce, gdy zmienia się ich zawartość | okno „Opcje” → grupa „Obsługa źródeł danych” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
