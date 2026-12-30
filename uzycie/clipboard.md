# clipboard → schowek

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **26** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bclipboard(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Copy to Clipboard | Kopiuj do schowka | okno „O QGIS” | [qgsabout.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsabout.ui) |
| Copy to Clipboard | Kopiuj do schowka | kod: klasa `QgsGeoreferencerMainWindow` | [qgsgeorefmainwindow.cpp](https://github.com/qgis/QGIS/blob/master/src/app/georeferencer/qgsgeorefmainwindow.cpp#L2312) |
| Copy to Clipboard | Kopiuj do schowka | okno „Zapisz mapę jako obraz” (tekst ustawiany w kodzie) | [qgsmapsavedialog.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsmapsavedialog.cpp#L153) |
| Copy Log to Clipboard | Kopiuj dziennik do schowka | panel `QgsProcessingDialogBase` → karta „Plik zdarzeń” | [qgsprocessingalgorithmdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/processing/qgsprocessingalgorithmdialogbase.ui) |
| Copy “%1” to clipboard | Kopiuj “%1” do schowka | Kreator wyrażeń (lista funkcji i ich pomoc) | [qgsexpressioncalculatorlocatorfilter.cpp](https://github.com/qgis/QGIS/blob/master/src/app/locator/qgsexpressioncalculatorlocatorfilter.cpp#L54) |
| No features in clipboard. | Brak obiektów w schowku. | kod: klasa `QgsClipboard` | [qgsclipboard.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsclipboard.cpp#L641) |
| Paste colors from clipboard | Wklej kolory ze schowka | okno „Próbnik kolorów” | [qgscolordialog.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgscolordialog.ui) |
| Paste colors from clipboard | Wklej kolory ze schowka | panel `QgsCompoundColorWidgetBase` | [qgscompoundcolorwidget.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgscompoundcolorwidget.ui) |
| Copy Statistics to Clipboard | Kopiuj statystyki do schowka | okno „Statystyki” | [qgsstatisticalsummarybase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsstatisticalsummarybase.ui) |
| Import Content from Clipboard | Wklej dane ze schowka | panel `QgsTableEditorBase` → menu „Plik” | [qgstableeditorbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgstableeditorbase.ui) |
| Import Content From Clipboard | Wklej dane ze schowka | kod: klasa `QgsTableEditorDialog` | [qgstableeditordialog.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/tableeditor/qgstableeditordialog.cpp#L218) |
| Paste features from clipboard | Wklej obiekty ze schowka | okno „Tabela atrybutów” | [qgsattributetabledialog.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsattributetabledialog.ui) |
| Cut selected rows to clipboard | Wytnij zaznaczone wiersze do schowka | okno „Tabela atrybutów” | [qgsattributetabledialog.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsattributetabledialog.ui) |
| Copy selected rows to clipboard | Kopiuj zaznaczone wiersze do schowka | okno „Tabela atrybutów” | [qgsattributetabledialog.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsattributetabledialog.ui) |
| Measurements copied to clipboard | Skopiowano wyniki pomiarów do schowka. | kod: klasa `QgsMeasureDialog` | [qgsmeasuredialog.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsmeasuredialog.cpp#L878) |
| Could not copy the map to clipboard | Nie powiodło się kopiowanie mapy do schowka | okno „Zapisz mapę jako obraz” (tekst ustawiany w kodzie) | [qgsmapsavedialog.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsmapsavedialog.cpp#L466) |
| Successfully copied map to clipboard | Pomyślnie skopiowano mapę do schowka | okno „Zapisz mapę jako obraz” (tekst ustawiany w kodzie) | [qgsmapsavedialog.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsmapsavedialog.cpp#L458) |
| Paste features from clipboard (Ctrl+V) | Wklej obiekty ze schowka (Ctrl+V) | okno „Tabela atrybutów” | [qgsattributetabledialog.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsattributetabledialog.ui) |
| Cut selected rows to clipboard (Ctrl+X) | Wytnij zaznaczone wiersze do schowka (Ctrl+X) | okno „Tabela atrybutów” | [qgsattributetabledialog.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsattributetabledialog.ui) |
| Copy selected rows to clipboard (Ctrl+C) | Kopiuj zaznaczone wiersze do schowka (Ctrl+C) | okno „Tabela atrybutów” | [qgsattributetabledialog.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsattributetabledialog.ui) |
| Copy the Identified Feature to Clipboard | Kopiuj zidentyfikowany obiekt do schowka | okno „Wynik identyfikacji” | [qgsidentifyresultsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsidentifyresultsbase.ui) |
| Paste features in clipboard into a new OGR vector layer. | Wklej obiekty ze schowka jako nową warstwę wektorową OGR. | Okno główne QGIS → menu „Edycja” → „Wklej obiekty jako” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Separator between the measure columns copied to the clipboard | Separator kolumn pomiarowych kopiowanych do schowka | kod programu (bez przypisanej klasy) | [qgsmeasuredialog.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsmeasuredialog.cpp#L47) |
| Paste features in clipboard into a new temporary scratch layer. | Wklej obiekty ze schowka do nowej warstwy tymczasowej. | Okno główne QGIS → menu „Edycja” → „Wklej obiekty jako” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Importing content from clipboard will overwrite current table content. Are you sure? | Wklejenie danych ze schowka nadpisze zawartość tabeli. Czy chcesz kontynuować? | kod: klasa `QgsTableEditorDialog` | [qgstableeditordialog.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/tableeditor/qgstableeditordialog.cpp#L218) |
| Whether the header should be copied to the clipboard along the coordinates, distances | Czy wraz ze współrzędnymi i odległościami kopiować do schowka nagłówek | kod programu (bez przypisanej klasy) | [qgsmeasuredialog.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsmeasuredialog.cpp#L44) |
