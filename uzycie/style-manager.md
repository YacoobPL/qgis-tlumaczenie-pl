# style manager → Menedżer stylów

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 5 tekstów do poprawy).

Tekstów QGIS zawierających termin: **6** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bstyle[\s\-]*manager(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Style Manager | Zarządzanie stylem | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L12801) |
| Style Manager | Menedżer stylów | kod: klasa `QgsLayerStylingWidget` | [qgslayerstylingwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgslayerstylingwidget.cpp#L343) |
| Style Manager | Zarządzanie stylem | panel `QgsStyleItemsListWidgetBase` | [qgsstyleitemslistwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsstyleitemslistwidgetbase.ui) |
| Style Manager | Zarządzanie stylem | okno „Zarządzanie stylem” | [qgsstylemanagerdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsstylemanagerdialogbase.ui) |
| Style Manager… | Zarządzanie stylem… | Okno główne QGIS → menu „Ustawienia” (także pasek narzędzi „Projekt”) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| This algorithm extracts all style objects (including symbols, color ramps, text formats and label settings) from a QGIS project. The extracted symbols are saved to a QGIS style database (XML format), which can be managed and imported via the Style Manager dial… | Algorytm wyodrębnia wszystkie obiekty stylu (w tym symbole, palety kolorów, formatowanie tekstu i ustawienia etykiet) z projektu QGIS. Wyodrębnione symbole są zapisywane w bazie danych stylu QGIS (format XML), którą można zarządzać i importować za pomocą okna… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsprojectstylealgorithms.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsprojectstylealgorithms.cpp#L158) |
