# label anchor → punkt zakotwiczenia etykiety

Status: **do dyskusji**, pewność: niska. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **15** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\blabel[\s\-]*anchor(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Label Anchoring | Kotwiczenie etykiety | okno „Line Anchor Settings” | [qgslabellineanchorwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/labeling/qgslabellineanchorwidgetbase.ui) |
| Label Anchoring | Kotwiczenie etykiety | okno „Ustawienia etykietowania warstw” | [qgstextformatwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgstextformatwidgetbase.ui) |
| Label anchor point | Punkt odniesienia etykiety | panel `WidgetCurvedLineCallout` | [widget_curvedlinecallout.ui](https://github.com/qgis/QGIS/blob/master/src/ui/callouts/widget_curvedlinecallout.ui) |
| Label anchor point | Punkt odniesienia etykiety | panel `WidgetSimpleLineCallout` | [widget_simplelinecallout.ui](https://github.com/qgis/QGIS/blob/master/src/ui/callouts/widget_simplelinecallout.ui) |
| Move label anchor percent | Zmień procentowe położenie punktu zakotwiczenia etykiety | kod: klasa `QgsMapToolMoveLabel` | [qgsmaptoolmovelabel.cpp](https://github.com/qgis/QGIS/blob/master/src/app/labeling/qgsmaptoolmovelabel.cpp#L525) |
| Delete Label Anchor Percent | Usuń procentowe położenie punktu zakotwiczenia etykiety | kod: klasa `QgsMapToolMoveLabel` | [qgsmaptoolmovelabel.cpp](https://github.com/qgis/QGIS/blob/master/src/app/labeling/qgsmaptoolmovelabel.cpp#L790) |
| Delete Label Anchor Percent '%1' | Usuń procentowe położenie punktu zakotwiczenia etykiety '%1' | kod: klasa `QgsMapToolMoveLabel` | [qgsmaptoolmovelabel.cpp](https://github.com/qgis/QGIS/blob/master/src/app/labeling/qgsmaptoolmovelabel.cpp#L761) |
| Error encountered while removing stored label anchor percent | Napotkano błąd podczas usuwania zapisanego procentowego położenia punktu zakotwiczenia etykiety | kod: klasa `QgsMapToolMoveLabel` | [qgsmaptoolmovelabel.cpp](https://github.com/qgis/QGIS/blob/master/src/app/labeling/qgsmaptoolmovelabel.cpp#L794) |
| The label anchor type column “%1” does not exist in the layer | Kolumna „%1” określająca typ zakotwiczenia etykiety nie istnieje w warstwie | kod: klasa `QgsMapToolMoveLabel` | [qgsmaptoolmovelabel.cpp](https://github.com/qgis/QGIS/blob/master/src/app/labeling/qgsmaptoolmovelabel.cpp#L313) |
| The label anchor percent column “%1” does not exist in the layer | Kolumna „%1” określająca procentowe położenie zakotwiczenia etykiety nie istnieje w warstwie | kod: klasa `QgsMapToolMoveLabel` | [qgsmaptoolmovelabel.cpp](https://github.com/qgis/QGIS/blob/master/src/app/labeling/qgsmaptoolmovelabel.cpp#L301) |
| The label anchor clipping column “%1” does not exist in the layer | Kolumna „%1” z ustawieniem przycinania dla zakotwiczenia etykiety nie istnieje w warstwie | kod: klasa `QgsMapToolMoveLabel` | [qgsmaptoolmovelabel.cpp](https://github.com/qgis/QGIS/blob/master/src/app/labeling/qgsmaptoolmovelabel.cpp#L307) |
| The label anchor text point column “%1” does not exist in the layer | Kolumna „%1” określająca punkt zakotwiczenia tekstu etykiety nie istnieje w warstwie | kod: klasa `QgsMapToolMoveLabel` | [qgsmaptoolmovelabel.cpp](https://github.com/qgis/QGIS/blob/master/src/app/labeling/qgsmaptoolmovelabel.cpp#L319) |
| Layer “%1” must be editable in order to remove stored label anchor percent | Warstwa “%1” musi być w trybie edycji, aby można było usunąć zapisane procentowe położenie punktu zakotwiczenia etykiety | kod: klasa `QgsMapToolMoveLabel` | [qgsmaptoolmovelabel.cpp](https://github.com/qgis/QGIS/blob/master/src/app/labeling/qgsmaptoolmovelabel.cpp#L790) |
| Labels are placed exactly on the label anchor only, and no other fallback placements are permitted. | Etykiety są umieszczane dokładnie tylko w miejscu kotwiczenia etykiety i żadne inne zastępcze miejsca docelowe nie są dozwolone. | okno „Line Anchor Settings” (tekst ustawiany w kodzie) | [qgslabellineanchorwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/labeling/qgslabellineanchorwidget.cpp#L152) |
| The label anchor is treated as a hint for the preferred label placement, but other placements close to the anchor point are permitted. | Miejsce kotwiczenia etykiety jest traktowane jako wskazówka dotycząca preferowanego umieszczenia etykiety, ale możliwe jest rozmieszczenie również w pobliżu punktu kotwiczenia. | okno „Line Anchor Settings” (tekst ustawiany w kodzie) | [qgslabellineanchorwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/labeling/qgslabellineanchorwidget.cpp#L156) |
