# dynamic CRS → dynamiczny (niezwiązany z płytą tektoniczną)

Status: **do potwierdzenia**, pewność: wysoka. Rozbieżność z obecnym tłumaczeniem: tak (szac. 2 tekstów do poprawy).

Tekstów QGIS zawierających termin: **3** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bdynamic[\s\-]*CRS(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Cannot transform between dynamic CRS at difference coordinate epochs | Nie można wykonać transformacji między dynamicznymi układami współrzędnych o różnych epokach współrzędnych | kod: klasa `QgsAppMissingGridHandler` | [qgsappcoordinateoperationhandlers.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsappcoordinateoperationhandlers.cpp#L328) |
| %1 is a dynamic CRS, but no coordinate epoch is set. Coordinates are ambiguous and of limited accuracy. | %1 jest dynamicznym układem współrzędnych, ale nie określono epoki współrzędnych. Współrzędne są niejednoznaczne i mają ograniczoną dokładność. | kod: klasa `QgsLayerTreeViewLowAccuracyIndicatorProvider` | [qgslayertreeviewlowaccuracyindicator.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgslayertreeviewlowaccuracyindicator.cpp#L65) |
| Based on a dynamic CRS, but no coordinate epoch is set. Coordinates are ambiguous and of limited accuracy. | Oparty na dynamicznym układzie współrzędnych, ale nie ustawiono epoki współrzędnych. Współrzędne są niejednoznaczne i mają ograniczoną dokładność. | kod: klasa `QgsMapLayer` | [qgsmaplayer.cpp](https://github.com/qgis/QGIS/blob/master/src/core/qgsmaplayer.cpp#L3390) |
