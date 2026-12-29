# editing buffer / edit buffer → bufor edycji

Status: **do potwierdzenia**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **3** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bediting[\s\-]*buffer(?:s|es|ed|d|ing)?\b|\bedit[\s\-]*buffer(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Local Edit Buffer | lokalny bufor edycji | okno „Właściwości projektu” (tekst ustawiany w kodzie) | [qgsprojectproperties.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsprojectproperties.cpp#L209) |
| ERROR: edit buffer of layer '%1' is not valid. | BŁĄD: bufor edycji warstwy '%1' jest nieprawidłowy. | kod: klasa `QgsVectorLayerEditBufferGroup` | [qgsvectorlayereditbuffergroup.cpp](https://github.com/qgis/QGIS/blob/master/src/core/vector/qgsvectorlayereditbuffergroup.cpp#L191) |
| Buffered transactional editing means that all editable layers in the buffered transaction group are toggled synchronously and all edits are saved in a local edit buffer. Saving changes is executed within a single transaction on all layers (per provider). | Buforowana edycja transakcyjna oznacza, że tryb edycji wszystkich edytowalnych warstw w grupie transakcji buforowanych jest przełączany jednocześnie, a wszystkie zmiany są zapisywane w lokalnym buforze edycji. Zapis zmian odbywa się w ramach jednej transakcji… | okno „Właściwości projektu” (tekst ustawiany w kodzie) | [qgsprojectproperties.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsprojectproperties.cpp#L223) |
