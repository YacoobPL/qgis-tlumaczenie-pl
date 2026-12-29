# spin box → pole liczbowe (z pokrętłem)

Status: **do dyskusji**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **3** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bspin[\s\-]*box(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Unlocked: spinbox disabled, cross section width from 3rd point. Click to lock for tolerance width. | Odblokowano: pole liczbowe wyłączone, szerokość przekroju na podstawie 3. punktu. Kliknij, aby zablokować i wyznaczać szerokość na podstawie tolerancji. | kod: klasa `Qgs3DMapClippingToleranceWidgetSettingsAction` | [qgs3dmapcanvaswidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/3d/qgs3dmapcanvaswidget.cpp#L1826) |
| Locked: spinbox enabled, cross section width from tolerance. Click to unlock for width from 3rd point. | Zablokowano: pole liczbowe włączone, szerokość przekroju na podstawie tolerancji. Kliknij, aby odblokować i wyznaczać szerokość na podstawie 3. punktu. | kod: klasa `Qgs3DMapClippingToleranceWidgetSettingsAction` | [qgs3dmapcanvaswidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/3d/qgs3dmapcanvaswidget.cpp#L1825) |
| Allows setting of numeric values from a specified range. The edit widget can be either a slider or a spin box. | Umożliwia zdefiniowanie wartości z określonego zakresu. Widżet edycji może być suwakiem lub obrotowy. | panel `QgsRangeConfigDlgBase` | [qgsrangeconfigdlgbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/editorwidgets/qgsrangeconfigdlgbase.ui) |
