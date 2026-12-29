# save edits / unsaved changes → Zapisz zmiany; niezapisane zmiany

Status: **do potwierdzenia**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 3 tekstów do poprawy).

Tekstów QGIS zawierających termin: **17** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bsave[\s\-]*edits(?:s|es|ed|d|ing)?\b|\bunsaved[\s\-]*changes(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Save edits | Zapisz zmiany | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L11391) |
| Save edits | Zapisz zmiany | okno „Tabela atrybutów” | [qgsattributetabledialog.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsattributetabledialog.ui) |
| Unsaved Changes | Niezapisane zmiany | kod: klasa `QgsQueryResultWidget` | [qgsqueryresultwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgsqueryresultwidget.cpp#L792) |
| Unsaved changes | Niezapisane zmiany | kod: klasa `ScriptEditorDialog` | — |
| Save edits (Ctrl+S) | Zapisz zmiany (Ctrl+S) | okno „Tabela atrybutów” | [qgsattributetabledialog.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsattributetabledialog.ui) |
| Values for '%1' have unsaved changes | Wartości w '%1' posiadają niezapisane zmiany | kod: klasa `QgsMultiEditToolButton` | [qgsmultiedittoolbutton.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/editorwidgets/qgsmultiedittoolbutton.cpp#L117) |
| Save edits to current layer, but continue editing | Zapisz zmiany w warstwie i kontynuuj edycję | Okno główne QGIS | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| There are unsaved changes in the query. Continue? | W zapytaniu są niezapisane zmiany. Kontynuować? | kod: klasa `QgsQueryResultWidget` | [qgsqueryresultwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgsqueryresultwidget.cpp#L792) |
| There are unsaved changes in the script. Continue? | Nie zapisano zmian w skrypcie. Kontynuować? | kod: klasa `ScriptEditorDialog` | — |
| There are unsaved changes in this model. Do you want to keep those? | W modelu są niezapisane zmiany. Czy chcesz zachować? | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsmodeldesignerdialog.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/processing/models/qgsmodeldesignerdialog.cpp#L740) |
| There are unsaved changes in this query. Do you want to save those? | W tym zapytaniu są niezapisane zmiany. Czy chcesz je zapisać? | kod: klasa `QgsQueryResultWidget` | [qgsqueryresultwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgsqueryresultwidget.cpp#L866) |
| There are unsaved changes in this script. Do you want to keep those? | W skrypcie są niezapisane zmiany. Czy chcesz zachować? | kod: klasa `PythonConsoleWidget` | — |
| There are unsaved changes in this script. Do you want to keep those? | W skrypcie są niezapisane zmiany. Czy chcesz zachować? | kod: klasa `ScriptEditorDialog` | — |
| Are you sure you want to discard all unsaved changes the current project? | Czy na pewno chcesz odrzucić wszystkie niezapisane zmiany w bieżącym projekcie? | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L6616) |
| Attribute table contains unsaved changes, do you want to save the changes? | Tabela atrybutów zawiera niezapisane zmiany. Czy chcesz zapisać zmiany? | okno „Tabela atrybutów rastra” (tekst ustawiany w kodzie) | [qgsrasterattributetablewidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/raster/qgsrasterattributetablewidget.cpp#L205) |
| Unable to save edits (probably you do not have permission to write to this location). | Nie można zapisać zmian (prawdopodobnie nie masz uprawnień do zapisu w tej lokalizacji). | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsmodeldesignerdialog.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/processing/models/qgsmodeldesignerdialog.cpp#L844) |
| The existing symbology for the raster will be replaced by a new symbology from the attribute table and any unsaved changes to the current symbology will be lost, do you want to proceed? | Istniejący styl rastra zostanie zastąpiony stylem z tabeli atrybutów i wszelkie niezapisane zmiany w obecnym stylu zostaną utracone, czy kontynuować? | okno „Tabela atrybutów rastra” (tekst ustawiany w kodzie) | [qgsrasterattributetablewidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/raster/qgsrasterattributetablewidget.cpp#L332) |
