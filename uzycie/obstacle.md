# obstacle → przeszkoda

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **13** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bobstacle(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Obstacles | Przeszkody | panel `QgsDiagramPropertiesBase` | [qgsdiagrampropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsdiagrampropertiesbase.ui) |
| Obstacles | Przeszkody | okno „Ustawienia etykietowania warstw” | [qgstextformatwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgstextformatwidgetbase.ui) |
| Obstacle factor | Współczynnik przeszkód | kod programu (bez przypisanej klasy) | [qgspallabeling.cpp](https://github.com/qgis/QGIS/blob/master/src/core/labeling/qgspallabeling.cpp#L294) |
| Obstacle Weight | Waga przeszkody | okno „Obstacle Settings” | [qgslabelobstaclesettingswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/labeling/qgslabelobstaclesettingswidgetbase.ui) |
| Obstacle Settings | Ustawienia przeszkód | okno „Obstacle Settings” (tekst ustawiany w kodzie) | [qgslabelobstaclesettingswidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/labeling/qgslabelobstaclesettingswidget.cpp#L28) |
| Diagram is an obstacle | Kartodiagram jest przeszkodą | kod programu (bez przypisanej klasy) | [qgsdiagramrenderer.cpp](https://github.com/qgis/QGIS/blob/master/src/core/qgsdiagramrenderer.cpp#L63) |
| Features act as obstacles | Obiekty działają jak przeszkody | okno „Ustawienia etykietowania warstw” → grupa „Przeszkody” | [qgstextformatwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgstextformatwidgetbase.ui) |
| Calculating obstacle costs | Obliczanie kosztów przeszkód | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmextractlabels.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmextractlabels.cpp#L454) |
| Feature is a label obstacle | Obiekt jest przeszkodą dla etykiety | kod programu (bez przypisanej klasy) | [qgspallabeling.cpp](https://github.com/qgis/QGIS/blob/master/src/core/labeling/qgspallabeling.cpp#L292) |
| Labels from this layer may freely overlap other labels or label obstacles without penalty. | Etykiety z tej warstwy mogą swobodnie nachodzić na inne etykiety lub przeszkody bez żadnych ograniczeń. | okno „Ustawienia etykietowania warstw” (tekst ustawiany w kodzie) | [qgstextformatwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgstextformatwidget.cpp#L2171) |
| When activated, features acting as obstacles discourage labels and diagrams from covering them. | Po aktywacji obiekty działające jak przeszkody zniechęcają etykiety i diagramy, które nie będą ich zakrywać. | okno „Ustawienia etykietowania warstw” → grupa „Przeszkody” | [qgstextformatwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgstextformatwidgetbase.ui) |
| If checked, then whitespace in the label text (eg spaces or tab characters) will be ignored when determining if labels overlap or collide with obstacles | Jeśli opcja jest zaznaczona, białe znaki w tekście etykiety (np. spacje lub znaki tabulacji) będą ignorowane podczas sprawdzania, czy etykiety nakładają się na siebie lub kolidują z przeszkodami | okno „Ustawienia etykietowania warstw” → grupa „Ustawienia główne” | [qgstextformatwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgstextformatwidgetbase.ui) |
| Setting a higher weight for obstacles means that labels are less likely to cover features in this layer. Only labels with a higher priority than this obstacle weight will be placed over these obstacles. | Ustawienie większej wagi przeszkód oznacza, że etykiety będą rzadziej zakrywały obiekty tej warstwy. Tylko etykiety o wyższym priorytecie niż waga przeszkody zostaną umieszczone nad tymi przeszkodami. | okno „Obstacle Settings” → grupa „Waga przeszkody” | [qgslabelobstaclesettingswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/labeling/qgslabelobstaclesettingswidgetbase.ui) |
