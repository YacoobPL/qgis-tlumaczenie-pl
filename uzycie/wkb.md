# WKB → WKB (skrót bez tłumaczenia); opisowo: format/reprezentacja WKB (binarna)

Status: **do dyskusji**, pewność: średnia. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **5** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `(?-i:\bWKB\b)`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Plain Text, WKB Geometry | zwykły tekst, geometria WKB | okno „Opcje” (tekst ustawiany w kodzie) | [qgsoptions.cpp](https://github.com/qgis/QGIS/blob/master/src/app/options/qgsoptions.cpp#L804) |
| Returns the Well-Known Binary (WKB) representation of a geometry | Zwraca reprezentację geometrii w formacie Well-Known Binary (WKB) | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Well-Known Binary (WKB) representation of a geometry (as a binary blob) | binarna reprezentacja geometrii Well-Known Binary (WKB) (jako binarny obiekt blob) | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Returns a geometry created from a Well-Known Binary (WKB) representation. | Zwraca geometrię utworzoną z binarnej reprezentacji Well-Known Binary (WKB). | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Controls the format used for the geometry column. Defaults to WKB. This is generally more space and processing efficient, but harder to inspect or use in simple applications than WKT (Well Known Text). | Kontroluje format używany w kolumnie geometrii. Domyślnie WKB. Generalnie jest to wydajniejsze pod względem miejsca i przetwarzania, ale trudniejsze do sprawdzania lub wykorzystania w prostych aplikacjach niż WKT (Well Known Text). | kod programu (bez przypisanej klasy) | [qgsvectorfilewriter.cpp](https://github.com/qgis/QGIS/blob/master/src/core/qgsvectorfilewriter.cpp#L2152) |
