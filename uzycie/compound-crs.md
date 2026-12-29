# compound CRS → złożony układ współrzędnych

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **5** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bcompound[\s\-]*CRS(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Layer CRS is a Compound CRS, specified Vertical CRS will be ignored | Warstwa ma złożony układ współrzędnych, wskazany pionowy układ współrzędnych zostanie zignorowany | kod programu (bez przypisanej klasy) | [qgsmaplayer.cpp](https://github.com/qgis/QGIS/blob/master/src/core/qgsmaplayer.cpp#L1363) |
| Project CRS is a Compound CRS, specified Vertical CRS will be ignored | Układ współrzędnych projektu jest układem złożonym, wskazany pionowy układ współrzędnych zostanie zignorowany | kod programu (bez przypisanej klasy) | [qgsproject.cpp](https://github.com/qgis/QGIS/blob/master/src/core/project/qgsproject.cpp#L1168) |
| Layer coordinate reference system is set to a compound CRS (%1), so the layer's vertical CRS is the vertical component of this CRS (%2). | Układ współrzędnych warstwy jest złożony (%1), więc pionowym układem współrzędnych warstwy jest składowa pionowa tego układu (%2). | okno „Właściwości wysokości chmury punktów” (tekst ustawiany w kodzie) | [qgspointcloudelevationpropertieswidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/pointcloud/qgspointcloudelevationpropertieswidget.cpp#L221) |
| Layer coordinate reference system is set to a compound CRS (%1), so the layer's vertical CRS is the vertical component of this CRS (%2). | Dla warstwy ustawiono złożony układ współrzędnych (%1), więc pionowy układ współrzędnych warstwy jest składową pionową tego układu (%2). | okno „Wysokościowe właściwości wektora” (tekst ustawiany w kodzie) | [qgsvectorelevationpropertieswidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/vector/qgsvectorelevationpropertieswidget.cpp#L390) |
| Project coordinate reference system is set to a compound CRS (%1), so the project's vertical CRS is the vertical component of this CRS (%2). | W projekcie ustawiono złożony układ współrzędnych (%1), więc pionowym układem współrzędnych projektu jest składowa pionowa tego układu (%2). | okno „Ustawienia wysokościowe projektu” (tekst ustawiany w kodzie) | [qgsprojectelevationsettingswidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/project/qgsprojectelevationsettingswidget.cpp#L184) |
