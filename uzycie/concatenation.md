# concatenation → łączenie (ciągów znaków); konkatenacja (termin techniczny)

Status: **do potwierdzenia**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 9 tekstów do poprawy).

Tekstów QGIS zawierających termin: **9** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bconcatenation(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Concatenation | Złączenie | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmstringconcatenation.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmstringconcatenation.cpp#L75) |
| Concatenation | Złączenie | okno „Połącz atrybuty obiektu” (tekst ustawiany w kodzie) | [qgsmergeattributesdialog.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsmergeattributesdialog.cpp#L454) |
| String concatenation | Złączenie ciągów znaków | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmstringconcatenation.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmstringconcatenation.cpp#L38) |
| String Concatenation | Operator łączenia | panel `QgsExpressionBuilderWidgetBase` → karta „Wyrażenie” | [qgsexpressionbuilder.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsexpressionbuilder.ui) |
| string,concatenation,merge | string,concatenation,merge | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmstringconcatenation.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmstringconcatenation.cpp#L43) |
| '5' (if value in "name" field is NULL) or a concatenation of the two strings | '5' (jeśli wartość w polu "name" jest równa NULL) lub połączenie dwóch tekstów | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Joins two values together into a string. If one of the values is NULL the result will be NULL. See the concat function for an alternative concatenation behavior. | Łączy dwie wartości w jeden tekst. Jeśli jedna z wartości jest NULL, wynikiem będzie NULL. Inne zachowanie przy łączeniu tekstu opisano dla funkcji concat . | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Concatenates several values to a single string. NULL values are converted to empty strings. Other values (like numbers) are converted to strings. See the \|\| function for an alternative concatenation behavior. | Łączy kilka wartości w jeden tekst. Wartości NULL są przekształcane w puste teksty. Inne wartości (np. liczby) są przekształcane w tekst. Inny sposób łączenia opisano przy funkcji \|\| . | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
| Addition of two values or concatenation of two strings. For numeric and datetime operations if either value is NULL the result will be NULL. For string concatenation NULL values from fields are treated as empty strings. Use the \|\| operator instead if NULL prop… | Dodawanie dwóch wartości lub łączenie dwóch tekstów. W przypadku operacji liczbowych oraz operacji na dacie i czasie, jeśli którakolwiek z wartości jest równa NULL, wynik będzie równy NULL. Przy łączeniu tekstów wartości NULL z pól są traktowane jako puste tek… | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
