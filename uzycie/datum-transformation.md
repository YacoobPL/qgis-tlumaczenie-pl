# datum transformation → transformacja współrzędnych (w oknach wyboru transformacji); transformacja między układami odniesienia (w opisach)

Status: **do dyskusji**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **7** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bdatum[\s\-]*transformation(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Datum Transformations | Transformacje współrzędnych | okno „Właściwości projektu” | [qgsprojectpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsprojectpropertiesbase.ui) |
| Select Datum Transformations (×2) | Wybór transformacji współrzędnych | okno „Wybór transformacji współrzędnych” | [qgscoordinateoperationwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgscoordinateoperationwidgetbase.ui) |
| Default Datum Transformations | Domyślne transformacje współrzędnych | okno „Opcje” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| Ask for datum transformation if several are available | Pytaj o wybór transformacji współrzędnych, jeśli dostępnych jest kilka | okno „Opcje” → grupa „Domyślne transformacje współrzędnych” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| Ask for datum transformation if several are available (defined in global setting) | Pytaj o wybór transformacji współrzędnych, jeśli dostępnych jest kilka (ustawienie globalne) | okno „Właściwości projektu” → grupa „Transformacje współrzędnych” | [qgsprojectpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsprojectpropertiesbase.ui) |
| Enter default datum transformations which will be used in any newly created project | Ustaw domyślne transformacje współrzędnych używane w nowo tworzonych projektach. | okno „Opcje” → grupa „Domyślne transformacje współrzędnych” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
