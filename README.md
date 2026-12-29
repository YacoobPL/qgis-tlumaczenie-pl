# Tłumaczenie QGIS na polski – glosariusz i narzędzia grupy roboczej

Materiały robocze grupy zajmującej się spójnością i jakością polskiego tłumaczenia interfejsu QGIS (aplikacja, Transifex). Na razie bez dokumentacji i strony internetowej QGIS.

**Stan: wersja robocza, przed spotkaniem inauguracyjnym.** Propozycje tłumaczeń w glosariuszu są propozycjami, a nie decyzjami grupy. Kolumny „Decyzja grupy” są jeszcze puste.

## Co tu jest

| Ścieżka | Zawartość |
|---|---|
| `glosariusz_QGIS_PL.xlsx` | Glosariusz do przeglądania w arkuszu (635 haseł EN → PL, źródła, pewność, status, rozbieżności z obecnym tłumaczeniem). Plik generowany – nie edytować ręcznie. |
| `glosariusz_QGIS_PL_transifex.csv` | Ten sam glosariusz w formacie do wczytania w Transifex. Plik generowany. |
| `dane/` | Źródło prawdy: te same dane jako pliki JSON, żeby każdą zmianę było widać w historii repozytorium. |
| `decyzje/kolejka_decyzji.md` | Decyzje przekrojowe (np. select/choose, Manager, typy multi-) ułożone według liczby tekstów, których dotyczą, z policzonymi wariantami obecnymi dziś w tłumaczeniu. |
| `uzycie/` | Dla każdego hasła strona z listą tekstów QGIS, w których występuje termin: dokładny tekst, obecne tłumaczenie, miejsce w interfejsie (menu → okno → karta → grupa, jeśli da się je ustalić) i link do pliku źródłowego. Indeks: `uzycie/README.md`; w arkuszu prowadzi do nich kolumna „Użycia w QGIS”. |
| `lista_robot/` | Pilotaż listy robót: konkretne teksty z Transifex, które łamią przyjęte już reguły (item = element, constraint = ograniczenie itd.). Kandydaci do przejrzenia, nie wyroki. |
| `zrodla/` | Dowody: eksport tłumaczenia z Transifex, wyniki poszukiwania źródeł i kontroli cytatów. |
| `narzedzia/` | Skrypty (Python), którymi to wszystko powstaje; opis w `narzedzia/README.md`. |

## Zasady, według których powstał glosariusz

- Tłumaczenia mają mieć oparcie w polskiej literaturze fachowej: aktach prawnych, materiałach GUGiK, normach PN-EN ISO 19xxx, podręcznikach i artykułach naukowych; dla terminów ogólnoinformatycznych w terminologii Microsoft i polskich lokalizacjach wolnego oprogramowania.
- Nie korzystamy z materiałów Esri/ArcGIS ani innych dostawców komercyjnego oprogramowania GIS jako źródła terminologii.
- Obecna praktyka w Transifex nie jest autorytetem. Służy do policzenia, ile tekstów trzeba poprawić.
- Niepewność jest zapisana jawnie: każde hasło ma pewność (wysoka / średnia / niska) i status („ustalone” albo „do decyzji”), a cytaty ze źródeł są sprawdzane w dokumentach (`[otwarto i sprawdzono cytat …]`, `[NIEZWERYFIKOWANE: …]`).
- Część haseł to terminy własne QGIS, których literatura nie zna. Dla nich potrzebna jest konwencja grupy, nie cytat.

## Jak zgłosić uwagę

Najprościej przez zgłoszenie (Issues) w tym repozytorium: termin, czego dotyczy uwaga i – jeśli to możliwe – źródło. Tryb podejmowania decyzji grupa ustali na spotkaniu inauguracyjnym.

## Pochodzenie danych i licencja

Plik `zrodla/2026-12-07/qgis_pl_transifex_2026-12-07.ts` to eksport polskiego tłumaczenia QGIS z Transifex (stan na 7.12.2026); należy do projektu QGIS i podlega jego licencji (GPL-2.0-or-later). Licencja pozostałych materiałów w tym repozytorium nie została jeszcze ustalona.

Część opracowania (wyszukiwanie i wstępna ocena źródeł, skrypty) powstała z pomocą asystenta AI; cytaty zostały sprawdzone mechanicznie w dokumentach źródłowych, ale całość wymaga przeglądu przez grupę.
