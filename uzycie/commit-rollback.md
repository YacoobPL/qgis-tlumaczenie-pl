# commit / rollback → zatwierdź / zatwierdzenie; wycofaj / wycofanie

Status: **do dyskusji**, pewność: wysoka. Rozbieżność z obecnym tłumaczeniem: tak (szac. 10 tekstów do poprawy).

Tekstów QGIS zawierających termin: **26** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bcommit(?:s|es|ed|d|ing)?\b|\brollback(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| rollback | cofnij | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L11436) |
| Rollback | Cofnij | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L11562) |
| Commit Errors | Błędy przesyłania | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L8094) |
| Commit errors | Błędy przesyłania | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L8109) |
| Commit Errors | Błędy przesyłania | kod: klasa `QgsGuiVectorLayerTools` | [qgsguivectorlayertools.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsguivectorlayertools.cpp#L220) |
| Commit errors | Błędy przesyłania | kod: klasa `QgsGuiVectorLayerTools` | [qgsguivectorlayertools.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsguivectorlayertools.cpp#L238) |
| Commit errors: %1 | Błędy przesyłania: %1 | kod: klasa `QgsVectorLayer` | [qgsvectorlayer.cpp](https://github.com/qgis/QGIS/blob/master/src/core/vector/qgsvectorlayer.cpp#L4233) |
| No Changes to Commit | Brak zmian do zatwierdzenia | kod: klasa `QgsMultiEditToolButton` | [qgsmultiedittoolbutton.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/editorwidgets/qgsmultiedittoolbutton.cpp#L59) |
| Rollback for All Layers | Cofnij dla wszystkich warstw | Okno główne QGIS | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Could not commit changes | Nie można zatwierdzić zmian | kod: klasa `EliminateSelection` | — |
| Could not commit changes | Nie można zatwierdzić zmian | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L8091) |
| Could not commit transaction | Nieudane zatwierdzenie transakcji | kod: klasa `QgsOracleProvider` | [qgsoracleprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/oracle/qgsoracleprovider.cpp#L1465) |
| Unable to commit transaction | Nieudane zatwierdzenie transakcji | kod: klasa `QOCISpatialDriver` | [qsql_ocispatial.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/oracle/ocispatial/qsql_ocispatial.cpp#L3741) |
| Could not rollback transaction | Nieudane cofnięcie transakcji | kod: klasa `QgsOracleProvider` | [qgsoracleprovider.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/oracle/qgsoracleprovider.cpp#L1510) |
| Rollback for Selected Layer(s) | Cofnij dla zaznaczonych warstw | Okno główne QGIS | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Unable to rollback transaction | Nieudane cofnięcie transakcji | kod: klasa `QOCISpatialDriver` | [qsql_ocispatial.cpp](https://github.com/qgis/QGIS/blob/master/src/providers/oracle/ocispatial/qsql_ocispatial.cpp#L3761) |
| Auth db FAILED to rollback changes | Wycofanie zmian w DB uwierzytelniania NIE POWIODŁO SIĘ | kod: klasa `QgsAuthConfigurationStorageDb` | [qgsauthconfigurationstoragedb.cpp](https://github.com/qgis/QGIS/blob/master/src/core/auth/qgsauthconfigurationstoragedb.cpp#L236) |
| Could not commit changes to layer %1 | Nie można zatwierdzić zmian dla warstwy %1 | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L8091) |
| Could not commit changes to layer %1 | Nie można zatwierdzić zmian dla warstwy %1 | kod: klasa `QgsGuiVectorLayerTools` | [qgsguivectorlayertools.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgsguivectorlayertools.cpp#L221) |
| Could not commit changes to layer %1 Errors: %2 | Nie można zatwierdzić zmian dla warstwy %1 Błędy: %2 | kod: klasa `QgsAppGpsDigitizing` | [qgsappgpsdigitizing.cpp](https://github.com/qgis/QGIS/blob/master/src/app/gps/qgsappgpsdigitizing.cpp#L363) |
| Could not commit transaction Database: %1 Error: %2 | Nie można zatwierdzić transakcji Baza danych: %1 Błąd: %2 | kod: klasa `QgsDwgImporter` | [qgsdwgimporter.cpp](https://github.com/qgis/QGIS/blob/master/src/app/dwg/qgsdwgimporter.cpp#L302) |
| Print in shell script style (with Git commit reference) | Drukuj w stylu skryptu powłoki (z odniesieniem do commitu Git) | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| ERROR: could not commit a transaction, detailed error: '%1'. | BŁĄD: nie można zatwierdzić transakcji, dokładny opis błędu: '%1'. | kod: klasa `QgsVectorLayerEditBufferGroup` | [qgsvectorlayereditbuffergroup.cpp](https://github.com/qgis/QGIS/blob/master/src/core/vector/qgsvectorlayereditbuffergroup.cpp#L298) |
| Can't rollback after start editing failure. Roll back detailed errors: %1 | Nie można wycofać zmian po nieudanej próbie rozpoczęcia edycji. Szczegóły błędów wycofywania: %1 | kod: klasa `QgsVectorLayerEditBufferGroup` | [qgsvectorlayereditbuffergroup.cpp](https://github.com/qgis/QGIS/blob/master/src/core/vector/qgsvectorlayereditbuffergroup.cpp#L113) |
| Trying to commit changes without a layer specified. This only works if the transaction mode is buffered | Próba zatwierdzenia zmian bez wskazania warstwy. Jest to możliwe tylko w buforowanym trybie transakcji | kod: klasa `QgsProject` | [qgsproject.cpp](https://github.com/qgis/QGIS/blob/master/src/core/project/qgsproject.cpp#L829) |
| When enabled, default values will be evaluated as early as possible. This will fill default values in the add feature form already and not only create them on commit. Only supported for postgres, GPKG, spatialite and oracle. | Po włączeniu wartości domyślne zostaną ocenione tak wcześnie, jak to możliwe. Spowoduje to wypełnienie domyślnych wartości w formularzu dodawania obiektu, a nie tylko utworzenie ich po zatwierdzeniu. Obsługiwane tylko dla postgres, GPKG, spatialite i oracle. | okno „Właściwości projektu” → grupa „Sposób edycji” | [qgsprojectpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsprojectpropertiesbase.ui) |
