# SQL statement → instrukcja SQL (statement)

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 12 tekstów do poprawy).

Tekstów QGIS zawierających termin: **18** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bSQL[\s\-]*statement(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| SQL Statement | Wyrażenie SQL | okno „Kreator zapytań SQL” | [qgssqlcomposerdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgssqlcomposerdialogbase.ui) |
| Execute any SQL statement | Wykonaj dowolne zapytanie SQL | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| SQL statement to OGC Filter error: | Błąd zapytania SQL do filtra OGC: | kod: klasa `QgsWFSSharedData` | [qgswfsshareddata.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/wfs/qgswfsshareddata.cpp#L204) |
| Error executing SQL statement %1: %2 | Błąd wykonywania wyrażenia SQL %1: %2 | kod programu (bez przypisanej klasy) | [qgsogrproviderconnection.cpp](https://github.com/qgis/QGIS/blob/master/src/core/providers/ogr/qgsogrproviderconnection.cpp#L894) |
| SQL statement failed Database: %1 SQL: %2 Error: %3 | Błąd wyrażenia SQL Baza danych: %1 SQL: %2 Błąd: %3 | kod: klasa `QgsDwgImporter` | [qgsdwgimporter.cpp](https://github.com/qgis/QGIS/blob/master/src/app/dwg/qgsdwgimporter.cpp#L253) |
| An error occurred during evaluation of the SQL statement. | Wystąpił błąd podczas wykonywania wyrażenia SQL. | okno „Kreator zapytań SQL” (tekst ustawiany w kodzie) | [qgssqlcomposerdialog.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgssqlcomposerdialog.cpp#L216) |
| WHERE condition of SQL statement without 'where' keyword' | Warunek WHERE instrukcji SQL bez słowa kluczowego 'where' | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| WHERE conditions of SQL statement without 'where' keyword | Warunki WHERE instrukcji SQL bez słowa kluczowego 'where' | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Ambiguous use of * in SQL statement %1 with multiple tables | Niejednoznaczne użycie * w instrukcji SQL %1 z wieloma tabelami | kod programu (bez przypisanej klasy) | [qgsogrproviderconnection.cpp](https://github.com/qgis/QGIS/blob/master/src/core/providers/ogr/qgsogrproviderconnection.cpp#L784) |
| To WHERE conditions of SQL statement without 'where' keyword | Warunki WHERE instrukcji SQL dla obiektów docelowych bez słowa kluczowego 'where' | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| From WHERE conditions of SQL statement without 'where' keyword | Z warunków WHERE instrukcji SQL, bez słowa kluczowego 'where' | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Set1 WHERE conditions of SQL statement without 'where' keyword | Warunki WHERE instrukcji SQL dla zbioru 1 bez słowa kluczowego 'where' | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Set2 WHERE conditions of SQL statement without 'where' keyword | Warunki WHERE dla Set2 w instrukcji SQL, bez słowa kluczowego 'where' | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Sink WHERE conditions of SQL statement without 'where' keyword | Warunki WHERE instrukcji SQL dla ujść, bez słowa kluczowego 'where' | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| GROUP BY conditions of SQL statement without 'group by' keyword | Warunki GROUP BY instrukcji SQL bez słowa kluczowego 'group by' | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Source WHERE conditions of SQL statement without 'where' keyword | Warunki WHERE instrukcji SQL dla źródła, bez słowa kluczowego 'where' | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Input vector layers to query. Inside the SQL statement, these layers are referenced as 'input1', 'input2', ..., 'inputN' according to their order in this list. | Wejściowe warstwy wektorowe do odpytania. W instrukcji SQL odwołania do tych warstw mają postać 'input1', 'input2', ..., 'inputN', zgodnie z ich kolejnością na tej liście. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmexecutesql.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmexecutesql.cpp#L100) |
| This is the SQL query editor. The SQL statement can select data from several tables, but it must compulsory include the main typename %1 in the selected tables, and only the geometry column of the main typename can be used as the geometry column of the resulti… | To jest edytor zapytania SQL. Wyrażenie SQL może wybrać dane z kilku tabel, ale obowiązkowo musi zawierać główną nazwę %1 w wybranych tabelach, a tylko kolumna geometrii głównego typu może być użyta jako kolumna geometrii warstwy wynikowej. | okno „Kreator zapytań SQL” (tekst ustawiany w kodzie) | [qgssqlcomposerdialog.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgssqlcomposerdialog.cpp#L782) |
