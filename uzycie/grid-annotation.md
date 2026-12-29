# grid annotation → opis siatki (opisy współrzędnych)

Status: **do potwierdzenia**, pewność: wysoka. Rozbieżność z obecnym tłumaczeniem: tak (szac. 8 tekstów do poprawy).

Tekstów QGIS zawierających termin: **9** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bgrid[\s\-]*annotation(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Grid Annotation Font | Czcionka opisu siatki | okno „Opcje mapy” (tekst ustawiany w kodzie) | [qgslayoutmapgridwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/layout/qgslayoutmapgridwidget.cpp#L643) |
| Draw map grid annotation | Rysuj adnotacje siatki mapy | kod programu (bez przypisanej klasy) | [qgslayoutobject.cpp](https://github.com/qgis/QGIS/blob/master/src/core/layout/qgslayoutobject.cpp#L125) |
| Current grid annotation value. | Wartość bieżącego opisu współrzędnej. | Kreator wyrażeń (lista funkcji i ich pomoc) | [qgsexpression.cpp](https://github.com/qgis/QGIS/blob/master/src/core/expression/qgsexpression.cpp#L896) |
| Map grid annotation display top | Wyświetlanie adnotacji siatki mapy u góry | kod programu (bez przypisanej klasy) | [qgslayoutobject.cpp](https://github.com/qgis/QGIS/blob/master/src/core/layout/qgslayoutobject.cpp#L113) |
| Map grid annotation display left | Wyświetlanie adnotacji siatki mapy po lewej stronie | kod programu (bez przypisanej klasy) | [qgslayoutobject.cpp](https://github.com/qgis/QGIS/blob/master/src/core/layout/qgslayoutobject.cpp#L109) |
| Map grid annotation display right | Wyświetlanie adnotacji siatki mapy po prawej stronie | kod programu (bez przypisanej klasy) | [qgslayoutobject.cpp](https://github.com/qgis/QGIS/blob/master/src/core/layout/qgslayoutobject.cpp#L111) |
| Map grid annotation display bottom | Wyświetlanie adnotacji siatki mapy u dołu | kod programu (bez przypisanej klasy) | [qgslayoutobject.cpp](https://github.com/qgis/QGIS/blob/master/src/core/layout/qgslayoutobject.cpp#L115) |
| Allows control over the visibility of individual grid annotations | Umożliwia sterowanie widocznością poszczególnych adnotacji siatki | kod programu (bez przypisanej klasy) | [qgslayoutobject.cpp](https://github.com/qgis/QGIS/blob/master/src/core/layout/qgslayoutobject.cpp#L125) |
| Current grid annotation axis (e.g., 'x' for longitude, 'y' for latitude). | Oś bieżącego opisu współrzędnych (np. "x" dla długości geograficznej, "y" dla szerokości geograficznej). . | Kreator wyrażeń (lista funkcji i ich pomoc) | [qgsexpression.cpp](https://github.com/qgis/QGIS/blob/master/src/core/expression/qgsexpression.cpp#L897) |
