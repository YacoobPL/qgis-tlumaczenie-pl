# split features → Podziel obiekty

Status: **do dyskusji**, pewność: niska. Rozbieżność z obecnym tłumaczeniem: tak (szac. 4 tekstów do poprawy).

Tekstów QGIS zawierających termin: **4** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bsplit[\s\-]*features(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Split Features | Rozdziel obiekty | Okno główne QGIS → menu „Edycja” → „Edytuj geometrię” (także pasek narzędzi „Zaawansowana digitalizacja”) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Split features | Rozdziel obiekty | kod: klasa `QgsMapToolSplitFeatures` | [qgsmaptoolsplitfeatures.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsmaptoolsplitfeatures.cpp#L31) |
| Split features by character | Podziel obiekty według znaku | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmsplitfeaturesbyattributecharacter.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmsplitfeaturesbyattributecharacter.cpp#L40) |
| Exports layers to a DXF file. For each layer, you can choose a field whose values are used to split features in generated destination layers in the DXF output. If no field is chosen, you can still override the output layer name by directly entering a new outpu… | Eksportuje warstwy do pliku DXF. Dla każdej warstwy można wybrać pole, którego wartości służą do podziału obiektów między generowane warstwy docelowe w pliku DXF. Jeśli nie wybrano pola, nadal można zmienić nazwę warstwy wyjściowej, wpisując nową nazwę bezpośr… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmdxfexport.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmdxfexport.cpp#L54) |
