# vertex tool → Narzędzie wierzchołków

Status: **do dyskusji**, pewność: niska. Rozbieżność z obecnym tłumaczeniem: tak (szac. 4 tekstów do poprawy).

Tekstów QGIS zawierających termin: **5** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bvertex[\s\-]*tool(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| &Vertex Tool (All Layers) | Edycja &wierzchołków (wszystkie warstwy) | Okno główne QGIS → menu „Edycja” → „Edytuj geometrię” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| &Vertex Tool (Current Layer) | Edycja &wierzchołków (bieżąca warstwa) | Okno główne QGIS | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Topological points added by 'Vertex Tool' | Punkty topologiczne dodane przez 'Narzędzie wierzchołków' | kod: klasa `QgsVertexTool` | [qgsvertextool.cpp](https://github.com/qgis/QGIS/blob/master/src/app/vertextool/qgsvertextool.cpp#L2523) |
| Vertex Tool — Current Layer Manipulate vertices on the active layer: Right click to lock on a feature. Click and drag to select vertices by rectangle. Alt+click to select vertices by polygon. Shift+click/drag to add vertices to selection. Ctrl+click/drag to re… | Edycja wierzchołków - bieżąca warstwa Edycja wierzchołków na aktywnej warstwie: Kliknij prawym przyciskiem myszy, aby zaznaczyć obiekt. Kliknij i przeciągnij, aby zaznaczyć wierzchołki prostokątem. Alt+kliknięcie, aby wybrać wierzchołki wielokątem. Shift+klikn… | Okno główne QGIS (tekst ustawiany w kodzie) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Vertex Tool — All Layers Manipulate vertices on any editable layer: Right click to lock on a feature. Click and drag to select vertices by rectangle. Alt+click to select vertices by polygon. Shift+click/drag to add vertices to selection. Ctrl+click/drag to rem… | Edycja wierzchołków - wszystkie warstwie Edycja wierzchołków na jakiejkolwiek edytowalnej warstwie: Kliknij prawym przyciskiem myszy, aby zaznaczyć obiekt. Kliknij i przeciągnij, aby zaznaczyć wierzchołki prostokątem. Alt+kliknięcie, aby wybrać wierzchołki wie… | Okno główne QGIS (tekst ustawiany w kodzie) | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
