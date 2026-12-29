# world file → plik georeferencji (world file)

Status: **do dyskusji**, pewność: niska. Rozbieżność z obecnym tłumaczeniem: tak (szac. 8 tekstów do poprawy).

Tekstów QGIS zawierających termin: **12** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bworld[\s\-]*file(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| World file | Plik wpasowania world | kod: klasa `ExtractProjection` | — |
| Save World File | Zapis pliku wpasowania | kod: klasa `QgsGeoreferencerMainWindow` | [qgsgeorefmainwindow.cpp](https://github.com/qgis/QGIS/blob/master/src/app/georeferencer/qgsgeorefmainwindow.cpp#L1875) |
| Save world file | Zapisz plik wpasowania | okno „Kompozycja” → grupa „Ustawienia eksportu” | [qgslayoutwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/layout/qgslayoutwidgetbase.ui) |
| Output world file | Wyjściowy plik world file | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Generate world file | Generuj plik wpasowania | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmlayoutatlastoimage.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmlayoutatlastoimage.cpp#L100) |
| Generate world file | Generuj plik wpasowania | okno „Opcje eksportu obrazu” → grupa „Opcje eksportu” | [qgslayoutimageexportoptions.ui](https://github.com/qgis/QGIS/blob/master/src/ui/layout/qgslayoutimageexportoptions.ui) |
| Generate ESRI world file (.tfw) | Twórz plik wpasowania .tfw (ESRI) | panel `QgsTransformOptionsDialog` | [qgstransformtypedialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgstransformtypedialogbase.ui) |
| Create world file only (linear transforms) | Utwórz tylko plik wpasowania (transformacje liniowe) | okno „Ustawienia transformacji” → grupa „Ustawienia wyniku” | [qgstransformsettingsdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/georeferencer/qgstransformsettingsdialogbase.ui) |
| Append georeference information (embedded or via world file) | Dołącz informacje o georeferencji (osadzone lub przez plik world) | okno „Zapisz mapę jako obraz” | [qgsmapsavedialog.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsmapsavedialog.ui) |
| If checked, a separate world file which georeferences exported images will be created | Jeśli zaznaczone, zostanie utworzony oddzielny plik wpasowania world z georeferencjami eksportowanych obrazów | okno „Opcje eksportu obrazu” → grupa „Opcje eksportu” | [qgslayoutimageexportoptions.ui](https://github.com/qgis/QGIS/blob/master/src/ui/layout/qgslayoutimageexportoptions.ui) |
| If checked, a separate world file which georeferences exported images will be created | Jeśli zaznaczone, zostanie utworzony oddzielny plik wpasowania world z georeferencjami eksportowanych obrazów | okno „Kompozycja” → grupa „Ustawienia eksportu” | [qgslayoutwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/layout/qgslayoutwidgetbase.ui) |
| The selected file already seems to have a world file! Do you want to replace it with the new world file? | Wybrany plik ma już plik wpasowania. Zastąpić go nowym? | kod: klasa `QgsGeoreferencerMainWindow` | [qgsgeorefmainwindow.cpp](https://github.com/qgis/QGIS/blob/master/src/app/georeferencer/qgsgeorefmainwindow.cpp#L1686) |
