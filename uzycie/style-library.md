# style library → biblioteka stylów

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **3** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bstyle[\s\-]*library(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| QGIS style library | Biblioteka stylów QGIS | kod: klasa `QgsStyleXmlDataItem` | [qgsappbrowserproviders.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsappbrowserproviders.cpp#L356) |
| Copies the selected items to the default style library | Kopiuje wybrane elementy do biblioteki stylu domyślnego | okno „Zarządzanie stylem” | [qgsstylemanagerdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsstylemanagerdialogbase.ui) |
| This algorithm sets a vector layer's renderer to a categorized renderer using matching symbols from a style database. If no style file is specified, symbols from the user's current style library are used instead. The specified expression (or field name) is use… | Ten algorytm ustawia dla warstwy wektorowej sklasyfikowany renderer, używając pasujących symboli z bazy danych stylów. Jeśli nie wskazano pliku stylów, używane są symbole z bieżącej biblioteki stylów użytkownika. Podane wyrażenie (lub nazwa pola) służy do twor… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmcategorizeusingstyle.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmcategorizeusingstyle.cpp#L91) |
