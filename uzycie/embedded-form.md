# embedded form → formularz osadzony

Status: **do potwierdzenia**, pewność: wysoka. Rozbieżność z obecnym tłumaczeniem: tak (szac. None tekstów do poprawy).

Tekstów QGIS zawierających termin: **4** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bembedded[\s\-]*form(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Show embedded form | Pokaż osadzony formularz | panel `QgsRelReferenceConfigDlgBase` | [qgsrelationreferenceconfigdlgbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/editorwidgets/qgsrelationreferenceconfigdlgbase.ui) |
| Only usable in an embedded form context, represents the feature currently being edited in the parent form. Can be used in a form/row context to filter the related features using a value from the feature currently edited in the parent form, to make sure that th… | Dostępna tylko w kontekście osadzonego formularza, reprezentuje obiekt obecnie edytowany w formularzu nadrzędnym. Może służyć w kontekście formularza/wiersza do filtrowania powiązanych obiektów przy użyciu wartości z obiektu obecnie edytowanego w formularzu na… | kod: klasa `current_parent_feature` | [qgsexpression.cpp](https://github.com/qgis/QGIS/blob/master/src/core/expression/qgsexpression.cpp#L999) |
| Only usable in an embedded form context, represents the geometry of the feature currently being edited in the parent form. Can be used in a form/row context to filter the related features using a value from the feature currently edited in the parent form, to m… | Dostępna tylko w kontekście osadzonego formularza, reprezentuje geometrię obiektu obecnie edytowanego w formularzu nadrzędnym. Może służyć w kontekście formularza/wiersza do filtrowania powiązanych obiektów przy użyciu wartości z obiektu obecnie edytowanego w… | kod: klasa `current_parent_geometry` | [qgsexpression.cpp](https://github.com/qgis/QGIS/blob/master/src/core/expression/qgsexpression.cpp#L987) |
| Only usable in an embedded form context, this function returns the current, unsaved value of a field in the parent form currently being edited. This will differ from the parent feature's actual attribute values for features which are currently being edited or… | Ta funkcja działa wyłącznie w kontekście osadzonego formularza i zwraca bieżącą, niezapisaną wartość pola w obecnie edytowanym formularzu nadrzędnym. W przypadku obiektów, które są obecnie edytowane lub nie zostały jeszcze dodane do warstwy nadrzędnej, wartość… | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
