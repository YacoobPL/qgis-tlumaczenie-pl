# vertical datum → układ wysokościowy

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **1** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bvertical[\s\-]*datum(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| If checked, the z coordinates will also be transformed. This requires that the z coordinates in the geometries represent height relative to the vertical datum of the source CRS (generally ellipsoidal heights) and are expressed in its vertical units (generally… | Jeśli opcja jest zaznaczona, współrzędne z również zostaną poddane transformacji. Wymaga to, aby współrzędne z geometrii reprezentowały wysokość względem pionowego układu odniesienia źródłowego układu współrzędnych (zazwyczaj wysokość elipsoidalną) i były wyra… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmtransform.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmtransform.cpp#L39) |
