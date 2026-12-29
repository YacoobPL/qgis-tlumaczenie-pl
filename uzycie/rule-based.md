# rule-based → Oparty na regułach

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **7** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\brule[\s\-]*based(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Rule-based | Oparte na regułach | kod programu (bez przypisanej klasy) | [qgsrendererregistry.cpp](https://github.com/qgis/QGIS/blob/master/src/core/symbology/qgsrendererregistry.cpp#L48) |
| Rule-based | Oparte na regułach | kod: klasa `QgsVectorLayer3DRendererWidget` | [qgsvectorlayer3drendererwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/3d/qgsvectorlayer3drendererwidget.cpp#L142) |
| Rule-based Labeling | Etykietowanie oparte na regułach | kod: klasa `QgsLabelingWidget` | [qgslabelingwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/labeling/qgslabelingwidget.cpp#L50) |
| Rule-based Labeling | Etykietowanie oparte na regułach | kod: klasa `QgsVectorTileBasicLabelingWidget` | [qgsvectortilebasiclabelingwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/vectortile/qgsvectortilebasiclabelingwidget.cpp#L339) |
| Update Rules from 2D Rule-based Renderer | Aktualizuj Reguły z Modułu renderującego 2D opartego na Regułach | kod: klasa `QgsRuleBased3DRendererWidget` | [qgsrulebased3drendererwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/3d/qgsrulebased3drendererwidget.cpp#L75) |
| Requires a rule-based 2D symbology on the layer | Wymaga symbolizacji 2D opartej na regułach dla warstwy | kod: klasa `QgsRuleBased3DRendererWidget` | [qgsrulebased3drendererwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/3d/qgsrulebased3drendererwidget.cpp#L115) |
| The layer will automatically be redrawn whenever the temporal range is changed, but no time based filtering will be applied to the features. This configuration is useful when the layer has symbology settings which vary based on the temporal range. For instance… | Warstwa będzie automatycznie rysowana ponownie za każdym razem, gdy zmieni się zakres czasowy, ale do obiektów nie zostanie zastosowane żadne filtrowanie oparte na czasie. Ta konfiguracja jest przydatna, gdy warstwa ma ustawioną symbolizację, która zależy od z… | panel `QgsVectorLayerTemporalPropertiesWidgetBase` → grupa „Dynamiczna kontrola czasu” | [qgsvectorlayertemporalpropertieswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsvectorlayertemporalpropertieswidgetbase.ui) |
