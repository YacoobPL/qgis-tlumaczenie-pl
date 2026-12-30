# field length → długość pola

Status: **do dyskusji**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **10** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bfield[\s\-]*length(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Field length | Długość pola | kod: klasa `FieldsPyculator` | — |
| Field length | Długość pola | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmaddtablefield.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmaddtablefield.cpp#L116) |
| Output field length | Długość pola wyjściowego | okno „Kalkulator pól” → grupa „Twórz nowe pole” | [qgsfieldcalculatorbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsfieldcalculatorbase.ui) |
| Result field length | Długość pola wynikowego | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmfieldcalculator.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmfieldcalculator.cpp#L105) |
| String of length %1 exceeds maximum field length (%2) | Tekst o długości %1 przekracza maksymalną długość pola (%2) | kod programu (bez przypisanej klasy) | [qgsfield.cpp](https://github.com/qgis/QGIS/blob/master/src/core/qgsfield.cpp#L736) |
| Value '%1' has been trimmed (maximum field length: %2) | Wartość '%1' została skrócona (maksymalna długość pola: %2) | kod: klasa `QgsValueMapConfigDlg` | [qgsvaluemapconfigdlg.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/editorwidgets/qgsvaluemapconfigdlg.cpp#L142) |
| Field length / width | Długość / szerokość pola | okno „Nowa warstwa GeoPackage” → grupa „Nowe pole” | [qgsnewgeopackagelayerdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsnewgeopackagelayerdialogbase.ui) |
| %1 field in layer %2 has different field length than the destination layer (%3 vs %4). %1 field length will be extended to match the larger of the two. | Pole %1 w warstwie %2 ma inną długość niż pole w warstwie docelowej (%3 w porównaniu z %4). Długość pola %1 zostanie zwiększona do większej z tych dwóch wartości. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmmergevector.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmmergevector.cpp#L201) |
| Total length of field (including the number of digits after the decimal place for decimal fields). For example 123.45 requires a decimal field length of 5, and 123456 requires an integer field length of 6. | Całkowita długość pola (w tym liczba cyfr po przecinku dla pól dziesiętnych). Np. 123.45 wymaga długości pola równej 5, a 123456 wymaga długości pola równej 6. | okno „Dodaj pole” | [qgsaddattrdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsaddattrdialogbase.ui) |
| Total length of field (including the number of digits after the decimal place for decimal fields). For example 123.45 requires a decimal field length of 5, and 123456 requires an integer field length of 6. | Całkowita długość pola (w tym liczba cyfr po przecinku dla pól dziesiętnych). Np. 123.45 wymaga długości pola równej 5, a 123456 wymaga długości pola równej 6. | okno „Kalkulator pól” → grupa „Twórz nowe pole” | [qgsfieldcalculatorbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsfieldcalculatorbase.ui) |
