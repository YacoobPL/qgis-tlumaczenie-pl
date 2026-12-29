# on-the-fly reprojection → przeliczanie (transformacja) układu współrzędnych w locie

Status: **do dyskusji**, pewność: niska. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **4** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem (ustawionym ręcznie): `on[- ]the[- ]fly`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Create on-the-fly raster instead of writing layer to disk | Utwórz raster wirtualny zamiast zapisywać wynik na dysku | okno „Kalkulator rastra” → grupa „Warstwa wynikowa” | [qgsrastercalcdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsrastercalcdialogbase.ui) |
| Create on-the-fly dataset group instead of writing layer to disk | Twórz grupę zbiorów danych w locie zamiast zapisywać warstwę na dysku | okno „Kalkulator siatki” → grupa „Warstwa wynikowa” | [qgsmeshcalculatordialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/mesh/qgsmeshcalculatordialogbase.ui) |
| Should update files be incorporated into the base data on the fly. | Czy zaktualizowane pliki powinny być rejestrowane w bazie danych w locie. | kod programu (bez przypisanej klasy) | [qgsvectorfilewriter.cpp](https://github.com/qgis/QGIS/blob/master/src/core/qgsvectorfilewriter.cpp#L2028) |
| TS file generated with source language %1. - open it with Qt Linguist - translate strings - save the TS file with the suffix of the target language (e.g. _de.ts) - release to get the QM file including the suffix (e.g. aproject_de.qm) - open the original QGIS f… | Plik TS wygenerowany w języku źródłowym %1. - otwórz go za pomocą Qt Linguist - przetłumacz teksty - zapisz plik TS z przyrostkiem języka docelowego (np. _de.ts) - wydaj, aby uzyskać plik QM zawierający przyrostek (np. aproject_de.qm) - otwórz oryginalny plik… | okno „Właściwości projektu” (tekst ustawiany w kodzie) | [qgsprojectproperties.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsprojectproperties.cpp#L2888) |
