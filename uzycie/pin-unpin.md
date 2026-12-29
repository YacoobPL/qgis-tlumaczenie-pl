# pin / unpin → przypnij / odepnij; przypięty / odpięty

Status: **do dyskusji**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **8** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bpin(?:s|es|ed|d|ing)?\b|\bunpin(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Pin labels | Przypnij etykiety | kod: klasa `QgsMapToolPinLabels` | [qgsmaptoolpinlabels.cpp](https://github.com/qgis/QGIS/blob/master/src/app/labeling/qgsmaptoolpinlabels.cpp#L38) |
| Pin to List | Przypnij do listy | kod: klasa `QgsRecentProjectsMenuEventFilter` | [qgsrecentprojectsmenueventfilter.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsrecentprojectsmenueventfilter.cpp#L76) |
| Unpin from List | Odepnij z listy | kod: klasa `QgsRecentProjectsMenuEventFilter` | [qgsrecentprojectsmenueventfilter.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsrecentprojectsmenueventfilter.cpp#L71) |
| Pin/Unpin Labels and Diagrams | Przypnij/odepnij etykiety i kartodiagramy | Okno główne QGIS → pasek narzędzi „Etykiety” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Uncheck to write labeling engine derived rotation on pin and NULL on unpin | Wyłącz, aby zapisać kąt obrotu etykiety przy przypięciu i NULL przy odpięciu. | okno „Ustawienia etykietowania warstw” → grupa „Oparte na danych” | [qgstextformatwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgstextformatwidgetbase.ui) |
| The last value will be reused. A pin button is added to toggle the behavior. When active, the last value will take priority over the default value. | Ostatnia wartość będzie używana ponownie. Dodawany jest przycisk z pinezką umożliwiający przełączanie tego zachowania. Po włączeniu ponownego używania ostatnia wartość ma priorytet nad wartością domyślną. | okno „Właściwości widżetu edycji” (tekst ustawiany w kodzie) | [qgsattributetypedialog.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/attributeformconfig/qgsattributetypedialog.cpp#L675) |
| The last value can be reused, however it will not be by default. A pin button is added to toggle the behavior. When active, the last value will take priority over the default value. | Ostatnia wartość może być używana ponownie, jednak domyślnie to zachowanie jest wyłączone. Dodawany jest przycisk z pinezką umożliwiający przełączanie tego zachowania. Po włączeniu ponownego używania ostatnia wartość ma priorytet nad wartością domyślną. | okno „Właściwości widżetu edycji” (tekst ustawiany w kodzie) | [qgsattributetypedialog.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/attributeformconfig/qgsattributetypedialog.cpp#L679) |
| Pin/Unpin Labels and Diagrams Click or marquee on label/diagram to pin. Shift clicking or marqueeing unpins labels and diagrams, while Ctrl (Cmd) toggles their state. Acts on all layers. | Przypnij/odepnij etykiety i diagramy Kliknij lub zaznacz etykietę/diagram do przypięcia. Kliknięcie lub zaznaczenie z Shiftem odpina etykiety i diagramy, a z Ctrl (Cmd) przełącza ich stan. Działa na wszystkich warstwach. | Okno główne QGIS → pasek narzędzi „Etykiety” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
