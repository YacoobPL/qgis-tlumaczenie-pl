# decimal separator → separator dziesiętny

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **6** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bdecimal[\s\-]*separator(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Decimal separator | Separator dziesiętny | panel `QgsBasicNumericFormatWidgetBase` | [qgsbasicnumericformatwidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/numericformats/qgsbasicnumericformatwidgetbase.ui) |
| Decimal separator is comma | Przecinek separatorem dziesiętnym | okno „Utwórz warstwę na podstawie pliku rozdzielanego separatorem” → grupa „Opcje wierszy i kolumn” | [qgsdelimitedtextsourceselectbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsdelimitedtextsourceselectbase.ui) |
| Number fields use comma for a decimal separator | W polach numerycznych przecinek oddziela część dziesiętną | okno „Utwórz warstwę na podstawie pliku rozdzielanego separatorem” → grupa „Opcje wierszy i kolumn” | [qgsdelimitedtextsourceselectbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsdelimitedtextsourceselectbase.ui) |
| Use a dot as the decimal separator, even if the current locale uses a different character | Użyj kropki jako separatora dziesiętnego, nawet jeśli bieżące ustawienia regionalne używają innego znaku | okno „Opcje” → grupa „Narzędzie pomiaru” → grupa „Kopiuj ustawienia” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| Maximum number of figures after decimal separator to write in coordinates. Defaults to 15. Truncation will occur to remove trailing zeros. | Maksymalna liczba cyfr po separatorze dziesiętnym do zapisu we współrzędnych. Domyślnie 15. Końcowe zera zostaną obcięte. | kod programu (bez przypisanej klasy) | [qgsvectorfilewriter.cpp](https://github.com/qgis/QGIS/blob/master/src/core/qgsvectorfilewriter.cpp#L1360) |
| Whether to use the locale decimal separator or always use the decimal point. Needed to export data as csv with a locale that uses a comma as its decimal separator. | Czy używać separatora dziesiętnego wynikającego z ustawień regionalnych, czy zawsze kropki dziesiętnej. Kropka jest potrzebna przy eksporcie danych do CSV w ustawieniach regionalnych używających przecinka dziesiętnego. | kod programu (bez przypisanej klasy) | [qgsmeasuredialog.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsmeasuredialog.cpp#L50) |
