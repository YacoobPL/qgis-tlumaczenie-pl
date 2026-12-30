# delimited text → tekst rozdzielany (separatorami); warstwa tekstu rozdzielanego

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 3 tekstów do poprawy).

Tekstów QGIS zawierających termin: **8** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bdelimited[\s\-]*text(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Delimited Text | CSV | kod programu (bez przypisanej klasy) | [qgsdelimitedtextprovidergui.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/delimitedtext/qgsdelimitedtextprovidergui.cpp#L33) |
| Add Delimited Text Layer | Dodaj warstwę tekstową CSV | Okno główne QGIS → menu „Warstwa” → „Dodaj warstwę” (także pasek narzędzi „Zarządzanie warstwami”) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Add Delimited Text Layer… | Dodaj warstwę tekstową CSV… | Okno główne QGIS → menu „Warstwa” → „Dodaj warstwę” (także pasek narzędzi „Zarządzanie warstwami”) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Delimited text file errors | Błędy pliku tekstowego rozdzielanego separatorami | kod: klasa `QgsDelimitedTextProvider` | [qgsdelimitedtextprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/delimitedtext/qgsdelimitedtextprovider.cpp#L1211) |
| Invalid delimited text file | Niepoprawny plik | okno „Utwórz warstwę na podstawie pliku rozdzielanego separatorem” (tekst ustawiany w kodzie) | [qgsdelimitedtextsourceselect.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/delimitedtext/qgsdelimitedtextsourceselect.cpp#L144) |
| Choose a Delimited Text File to Open | Wybierz plik tekstowy rozdzielany separatorami do otwarcia | okno „Utwórz warstwę na podstawie pliku rozdzielanego separatorem” (tekst ustawiany w kodzie) | [qgsdelimitedtextsourceselect.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/delimitedtext/qgsdelimitedtextsourceselect.cpp#L109) |
| Create a Layer from a Delimited Text File | Utwórz warstwę na podstawie pliku rozdzielanego separatorem | okno „Utwórz warstwę na podstawie pliku rozdzielanego separatorem” | [qgsdelimitedtextsourceselectbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsdelimitedtextsourceselectbase.ui) |
| %0 field %1 is not defined in delimited text file | %0 pole %1 nie jest zdefiniwane w pliku | kod: klasa `QgsDelimitedTextProvider` | [qgsdelimitedtextprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/delimitedtext/qgsdelimitedtextprovider.cpp#L410) |
