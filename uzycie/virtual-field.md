# virtual field → pole wirtualne

Status: **do dyskusji**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **5** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bvirtual[\s\-]*field(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Create virtual field | Twórz pole wirtualne | okno „Kalkulator pól” → grupa „Twórz nowe pole” | [qgsfieldcalculatorbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsfieldcalculatorbase.ui) |
| %1 field cannot be deleted, it is temporary virtual field used for topology symbol. | Nie można usunąć pola %1, ponieważ jest to tymczasowe pole wirtualne używane do symbolu topologii. | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | [qgsgrassvectormaplayer.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/grass/qgsgrassvectormaplayer.cpp#L732) |
| This layer does not support adding new provider fields. You can only add virtual fields. | Ta warstwa nie umożliwia dodawania nowych pól dostawcy. Można dodać jedynie pola wirtualne. | okno „Kalkulator pól” | [qgsfieldcalculatorbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsfieldcalculatorbase.ui) |
| Virtual fields, aliases, default value expressions and constraints from the form section and WMS/WFS exposure | Pola wirtualne, aliasy, wyrażenia wartości domyślnych i ograniczenia z sekcji formularza oraz udostępnianie w WMS/WFS | kod: klasa `QgsMapLayerStyleCategoriesModel` | [qgsmaplayerstylecategoriesmodel.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgsmaplayerstylecategoriesmodel.cpp#L238) |
| A virtual field will be recalculated every time it is used. Its definition will be saved in the project file. It will not be saved in the dataprovider and therefore its values not be available in other software. | Pole wirtualne jest aktualizowane w trakcie użycia. Jego definicja zostanie zapisana tylko w pliku projektu. Informacje nie będą dostępne dla innych programów, ponieważ nie będą zapisane w dostawcy. | okno „Kalkulator pól” → grupa „Twórz nowe pole” | [qgsfieldcalculatorbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsfieldcalculatorbase.ui) |
