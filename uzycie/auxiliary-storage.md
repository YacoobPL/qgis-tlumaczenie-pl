# auxiliary storage → magazyn danych pomocniczych

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 5 tekstów do poprawy).

Tekstów QGIS zawierających termin: **8** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bauxiliary[\s\-]*storage(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Auxiliary Storage | Dane pomocnicze | okno „Właściwości warstwy” | [qgsvectorlayerpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsvectorlayerpropertiesbase.ui) |
| Creating auxiliary storage | Tworzenie pamięci dyskowej | kod: klasa `QgsProject` | [qgsproject.cpp](https://github.com/qgis/QGIS/blob/master/src/core/project/qgsproject.cpp#L2231) |
| Auxiliary Storage : Choose Primary Key | Pamięć pomocnicza: wybierz klucz główny | okno „Pamięć pomocnicza: wybierz klucz główny” | [qgsnewauxiliarylayerdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsnewauxiliarylayerdialogbase.ui) |
| Auxiliary Storage : New Auxiliary Field | Magazyn pomocniczy: nowe pole pomocnicze | okno „Magazyn pomocniczy: nowe pole pomocnicze” | [qgsnewauxiliaryfielddialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsnewauxiliaryfielddialogbase.ui) |
| Unable to save auxiliary storage ('%1') | Nie można zapisać pamięci pomocniczej ('%1') | kod: klasa `QgsProject` | [qgsproject.cpp](https://github.com/qgis/QGIS/blob/master/src/core/project/qgsproject.cpp#L3328) |
| Are you sure you want to delete auxiliary storage for %1? | Czy na pewno chcesz usunąć pomocnicze dane dla %1? | okno „Właściwości warstwy” (tekst ustawiany w kodzie) | [qgsvectorlayerproperties.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/vector/qgsvectorlayerproperties.cpp#L1756) |
| Unable to save auxiliary storage file ('%1'). The project has been saved but the latest changes to auxiliary data cannot be recovered. It is recommended to reload the project. | Nie udało się zapisać pliku magazynu danych pomocniczych („%1”). Projekt został zapisany, ale nie udało się przywrócić ostatnich zmian w magazynie danych pomocniczych. Zaleca się ponowne wczytanie projektu. | kod: klasa `QgsProject` | [qgsproject.cpp](https://github.com/qgis/QGIS/blob/master/src/core/project/qgsproject.cpp#L4862) |
| Auxiliary storage tables can contain additional data that should only belong to the project file. For instance, specific location or rotation for labels. Auxiliary data are saved in qgd files. New fields can be added from any data-defined widget when needed. B… | Tabele danych pomocniczych mogą zawierać dodatkowe dane, które powinny przynależeć tylko do pliku projektu. Na przykład: specjalne ustawienia położenia lub obrotu dla etykiet. Dane pomocnicze są zapisywane w plikach *.qgd. Nowe pola mogą być dodawane kiedy zaj… | okno „Właściwości warstwy” | [qgsvectorlayerpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsvectorlayerpropertiesbase.ui) |
