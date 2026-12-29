# show all labels / overlapping labels / allow overlaps → pokaż wszystkie etykiety (również kolidujące); nakładające się etykiety; zezwalaj na nakładanie się

Status: **do potwierdzenia**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 3 tekstów do poprawy).

Tekstów QGIS zawierających termin: **6** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bshow[\s\-]*all[\s\-]*labels(?:s|es|ed|d|ing)?\b|\boverlapping[\s\-]*labels(?:s|es|ed|d|ing)?\b|\ballow[\s\-]*overlaps(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Overlapping labels | Nachodzące na siebie etykiety | okno „Ustawienia etykietowania warstw” | [qgstextformatwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgstextformatwidgetbase.ui) |
| Allow Overlaps if Required | Zezwalaj na nachodzenie na siebie, jeśli to konieczne | okno „Ustawienia etykietowania warstw” (tekst ustawiany w kodzie) | [qgstextformatwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgstextformatwidget.cpp#L380) |
| Allow Overlaps without Penalty | Zezwalaj na nachodzenie na siebie bez ograniczeń | okno „Ustawienia etykietowania warstw” (tekst ustawiany w kodzie) | [qgstextformatwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgstextformatwidget.cpp#L381) |
| Show all labels for all layers (i.e. including collisions) | Pokaż wszystkie etykiety dla wszystkich warstw (tj. łącznie z kolizjami) | okno „Autorozmieszczanie” | [qgslabelengineconfigdialog.ui](https://github.com/qgis/QGIS/blob/master/src/ui/labeling/qgslabelengineconfigdialog.ui) |
| The overlap mode controls whether overlapping labels are permitted for features in the layer, and how they should be handled. | Opcja ta określa, czy nakładające się etykiety są dozwolone dla obiektów w warstwie i jak powinny być one obsługiwane. | okno „Ustawienia etykietowania warstw” → grupa „Nachodzące na siebie etykiety” | [qgstextformatwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgstextformatwidgetbase.ui) |
| Overlapping labels will never be placed for the layer, even if it means some labels will be missing. (To see unplaced labels use the "Show Unplaced Labels" toolbar action.) | Nachodzące na siebie etykiety nigdy nie zostaną rozmieszczone na warstwie, nawet jeśli oznacza to brak niektórych etykiet (aby zobaczyć nierozmieszczone etykiety, użyj akcji "Pokaż nierozmieszczone etykiety" na pasku narzędzi). | okno „Ustawienia etykietowania warstw” (tekst ustawiany w kodzie) | [qgstextformatwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgstextformatwidget.cpp#L2165) |
