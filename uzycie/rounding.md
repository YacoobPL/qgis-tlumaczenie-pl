# rounding → zaokrąglanie

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **6** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\brounding(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Rounding direction | Kierunek zaokrąglania | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmroundrastervalues.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmroundrastervalues.cpp#L58) |
| Base n for rounding to multiples of n | Podstawa n dla zaokrąglania do wielokrotności n | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmroundrastervalues.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmroundrastervalues.cpp#L62) |
| Smooths the geometries in a line or polygon layer by adding vertices and rounding corners. | Wygładza geometrie w warstwie liniowej lub poligonowej przez dodawanie wierzchołków i zaokrąglanie narożników. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmsmooth.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmsmooth.cpp#L78) |
| Optional integer representing number of places to round decimals to. For negative integers the rounding is done to the left of the decimal point. | Opcjonalna liczba całkowita określająca liczbę miejsc po przecinku, do której należy zaokrąglić. Dla ujemnych liczb całkowitych zaokrąglenie odbywa się po lewej stronie przecinka dziesiętnego. | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Rounds a number to number of decimal places. The rounding is done to the nearest number. The ceil or floor functions can be used if rounding up or down is required. | Zaokrągla liczbę do określonej liczby miejsc po przecinku. Zaokrąglenie następuje do najbliższej wartości. Jeśli wymagane jest zaokrąglenie w górę lub w dół, można użyć funkcji ceil lub floor. | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| This algorithm rounds the cell values of a raster dataset to the specified number of decimals. Alternatively, a negative number of decimal places may be used to round values to powers of a base n (specified in the advanced parameter Base n). For example, with… | Ten algorytm zaokrągla wartości komórek rastrowego zestawu danych do określonej liczby miejsc dziesiętnych. Alternatywnie można użyć ujemnej liczby miejsc dziesiętnych, aby zaokrąglić wartości do potęg podstawy n (określonej w parametrze zaawansowanym Podstawa… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmroundrastervalues.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmroundrastervalues.cpp#L83) |
