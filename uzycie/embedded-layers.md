# embedded layers → warstwy osadzone; osadź (warstwy i grupy)

Status: **do potwierdzenia**, pewność: wysoka. Rozbieżność z obecnym tłumaczeniem: tak (szac. 3 tekstów do poprawy).

Tekstów QGIS zawierających termin: **4** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bembedded[\s\-]*layers(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Embedded layers | Warstwy osadzone | okno „Twórz warstwę wirtualną” | [qgsvirtuallayersourceselectbase.ui](https://github.com/qgis/QGIS/blob/master/src/providers/virtual/qgsvirtuallayersourceselectbase.ui) |
| Loading embedded layers | Wczytywanie osadzonych warstw | kod: klasa `QgsProject` | [qgsproject.cpp](https://github.com/qgis/QGIS/blob/master/src/core/project/qgsproject.cpp#L2489) |
| Embedded layers can be added to have SQL queries with layers that are independent from layers loaded by the current QGIS project. In particular, saving a virtual layer with embedded layers to a QLR file can be done to reuse its definition in another project. | Warstwy osadzone można dodawać, by umożliwić wykonywanie zapytań SQL dla warstw, które są niezależne od warstw wczytanych w bieżącym projekcie QGIS. Zapisanie warstwy wirtualnej z osadzonymi warstwami jako plik QLR umożliwi wykorzystanie jej definicji w innym… | okno „Twórz warstwę wirtualną” → grupa „Warstwy osadzone” | [qgsvirtuallayersourceselectbase.ui](https://github.com/qgis/QGIS/blob/master/src/providers/virtual/qgsvirtuallayersourceselectbase.ui) |
| This is the SQL query editor. You can edit here an SQL query referring to any existing vector layers or embedded layers. Virtual layers rely on SQLite and SpatiaLite. Any functions from SQLite or SpatiaLite can then be used in the query. To add or access geome… | To jest edytor zapytań SQL. Możesz w tym miejscu utworzyć zapytanie SQL odwołujące się do istniejących warstw wektorowych lub warstw osadzonych. Warstwy wirtualne opierają się na SQLite i SpatiaLite. Wszystkie funkcje SQLite lub SpatiaLite mogą więc zostać uży… | okno „Twórz warstwę wirtualną” → grupa „Zapytanie” | [qgsvirtuallayersourceselectbase.ui](https://github.com/qgis/QGIS/blob/master/src/providers/virtual/qgsvirtuallayersourceselectbase.ui) |
