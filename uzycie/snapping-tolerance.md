# snapping tolerance → tolerancja przyciągania

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **3** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bsnapping[\s\-]*tolerance(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Default snapping tolerance | Domyślna tolerancja przyciągania | okno „Opcje” → grupa „Przyciąganie” | [qgsoptionsbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsoptionsbase.ui) |
| Snapping Tolerance in Defined Units | Tolerancja przyciągania w zdefiniowanych jednostkach | kod: klasa `QgsSnappingWidget` | [qgssnappingwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgssnappingwidget.cpp#L218) |
| Specifies an optional snapping tolerance which can be used to improve the robustness of the triangulation | Określa opcjonalną tolerancję przyciągania, którą można wykorzystać do zwiększenia stabilności triangulacji | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmdelaunaytriangulation.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmdelaunaytriangulation.cpp#L74) |
