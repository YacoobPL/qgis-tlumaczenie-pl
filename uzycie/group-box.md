# group box → grupa (w formularzach i UI); pole grupy (opis techniczny widżetu)

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 6 tekstów do poprawy).

Tekstów QGIS zawierających termin: **14** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bgroup[\s\-]*box(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| GroupBox | Grupa | okno „QgsCollapsibleGroupBox” → grupa „Wygląd widżetu” | [qgsattributewidgeteditgroupbox.ui](https://github.com/qgis/QGIS/blob/master/src/ui/attributeformconfig/qgsattributewidgeteditgroupbox.ui) |
| GroupBox | Grupa | okno „Szablon opcji” | [qgsoptionsdialog_template.ui](https://github.com/qgis/QGIS/blob/master/src/ui/templates/qgsoptionsdialog_template.ui) |
| Group Box | Ramka grupy | kod: klasa `QgsAddAttributeFormContainerDialog` | [qgsaddtaborgroup.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgsaddtaborgroup.cpp#L48) |
| Group Box | Ramka grupy | kod: klasa `QgsAttributeFormContainerEdit` | [qgsattributeformcontaineredit.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/attributeformconfig/qgsattributeformcontaineredit.cpp#L63) |
| Add Group Box | Dodaj pudełko grupy | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsmodeldesignerdialog.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/processing/models/qgsmodeldesignerdialog.cpp#L381) |
| Add Group Box | Dodaj pudełko grupy | okno projektanta modeli Processing → menu „Edycja” | [qgsmodeldesignerdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/processing/models/qgsmodeldesignerdialogbase.ui) |
| Edit Group Box | Edytuj grupę | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsmodelcomponentgraphicitem.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/processing/models/qgsmodelcomponentgraphicitem.cpp#L2138) |
| Delete Group Box | Usuń grupę | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsmodelcomponentgraphicitem.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/processing/models/qgsmodelcomponentgraphicitem.cpp#L2149) |
| Group Box Properties | Właściwości grupy | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsmodelgroupboxdefinitionwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/processing/models/qgsmodelgroupboxdefinitionwidget.cpp#L103) |
| Group Box Properties | Właściwości ramki grupy | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsmodelgroupboxdefinitionwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/processing/models/qgsmodelgroupboxdefinitionwidget.cpp#L68) |
| A collapsible group box | Grupa zwijalna | kod: klasa `QgsCollapsibleGroupBoxPlugin` | [qgscollapsiblegroupboxplugin.cpp](https://github.com/qgis/QGIS/blob/master/src/customwidgets/qgscollapsiblegroupboxplugin.cpp#L75) |
| A group box to enter a map extent | Panel do wprowadzania zasięgu mapy | kod: klasa `QgsExtentGroupBoxPlugin` | [qgsextentgroupboxplugin.cpp](https://github.com/qgis/QGIS/blob/master/src/customwidgets/qgsextentgroupboxplugin.cpp#L75) |
| A collapsible group box with save state capability | Grupa zwijalna z możliwością zapisu stanu | kod: klasa `QgsCollapsibleGroupBoxPlugin` | [qgscollapsiblegroupboxplugin.cpp](https://github.com/qgis/QGIS/blob/master/src/customwidgets/qgscollapsiblegroupboxplugin.cpp#L80) |
| Default column count for group box containers in attribute forms | Domyślna liczba kolumn w kontenerach typu ramka grupy w formularzach atrybutów | kod programu (bez przypisanej klasy) | [qgsaddtaborgroup.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgsaddtaborgroup.cpp#L38) |
