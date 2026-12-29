# drag and drop designer (attribute form) → projektant „przeciągnij i upuść”

Status: **do potwierdzenia**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 4 tekstów do poprawy).

Tekstów QGIS zawierających termin: **4** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bdrag[\s\-]*and[\s\-]*drop[\s\-]*designer(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Drag and Drop Designer | projektowanie metodą Przeciągnij i upuść | kod: klasa `QgsAttributesFormProperties` | [qgsattributesformproperties.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/vector/qgsattributesformproperties.cpp#L64) |
| This configuration is available in the Drag and Drop Designer | Ta konfiguracja jest dostępna w projektowaniu Przeciągnij i upuść | kod: klasa `QgsAttributesFormProperties` | [qgsattributesformproperties.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/vector/qgsattributesformproperties.cpp#L606) |
| This configuration is available with double-click in the Drag and Drop Designer | Ta konfiguracja jest dostępna jako dwukrotne kliknięcie w projektowaniu Przeciągnij i upuść | kod: klasa `QgsAttributesFormProperties` | [qgsattributesformproperties.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/vector/qgsattributesformproperties.cpp#L640) |
| The action text defines what happens if the action is triggered. The content depends on the type. For the type Python the content should be Python code, if the action is triggered from a button widget embedded in a drag and drop designer form, the form instanc… | Tekst akcji określa, co się stanie po jej uruchomieniu. Treść zależy od typu akcji. Dla typu Python treść powinna być kodem Pythona. Jeśli akcja jest uruchamiana za pomocą widżetu przycisku osadzonego w formularzu utworzonym w projektancie metodą przeciągnij i… | panel `QgsAttributeActionPropertiesDialogBase` → grupa „Tekst akcji” | [qgsattributeactionpropertiesdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsattributeactionpropertiesdialogbase.ui) |
