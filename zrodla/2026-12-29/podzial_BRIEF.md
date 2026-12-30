# Rozdzielenie haseł zlepionych z kilku terminów (jedna paczka)

Glosariusz terminów interfejsu QGIS (EN → PL) ma hasła łączące różne terminy, np. „open / save / save as / export / import”. Na ekranie tłumacza podpowiedź przy „Save” pokazuje wtedy pięć odpowiedników naraz. Trzeba je rozdzielić tak, by każde hasło było jednym terminem. Pracujesz po polsku, z pełną ortografią.

Katalog: `zrodla/2026-12-29/` w katalogu projektu. Wejście: `podzial_N.json` (pełne hasła) i `istniejace_hasla.json` (wszystkie hasła [en, pl]). Wyjście: `podzial_N_wynik.json`. Nie zmieniaj żadnych innych plików.

## Zasady
1. Różne znaczenia lub różne polecenia = osobne hasła (record | row; undo | redo; WMS | WMTS | WFS | WCS; geoid | geoidal separation). Zostają razem TYLKO warianty nazwy tego samego pojęcia o tym samym polskim odpowiedniku (skrót i rozwinięcie, rzeczownik i czasownik tego samego rdzenia, synonimy).
2. `en` nowego hasła to sam termin, jak w interfejsie QGIS. Dopisek w nawiasie dawaj tylko, gdy termin ma w QGIS też inne znaczenie, a hasło obowiązuje tylko w jednym (np. „horizontal (label placement)”): takie hasła nie dają ostrzeżeń, więc nie nadużywaj nawiasów. Bez przedrostków typu „north:”.
3. NIE zmieniaj ustaleń merytorycznych: polskie odpowiedniki pochodzą z rozdzielanego hasła. Nie prowadź nowych badań i nie dopisuj źródeł. Definicję, alternatywy, stan w QGIS, uwagi i źródła rozdziel tak, by przy każdym haśle było tylko to, co jego dotyczy. Uwagę wspólną powtórz krótko. Treść cytatów, adresy i znaczniki w nawiasach kwadratowych przepisuj bez zmian.
4. Źródło daj hasłu tylko, gdy rzeczywiście dotyczy jego terminu. Gdy żadne nie dotyczy: `zrodla: ["Brak zweryfikowanego źródła dla tego terminu po rozdzieleniu hasła 29.12.2026."]`, pewność nie wyższa niż „średnia”, status „do dyskusji”.
5. Pewność i status dziedziczone (nie podwyższaj). `teksty_do_poprawy`: liczba tylko, jeśli wiadomo, którego terminu dotyczy, inaczej null. `rozbieznosc`: true tylko przy terminie, którego dotyczy. `decyzja_grupy` i `uwagi_grupy` bez zmian (puste), `nowe`: bez zmian.
6. Jeśli wydzielony termin już jest w `istniejace_hasla.json` (poza rozdzielanym hasłem), nie twórz dubla: wpisz go do `scalic` z informacją, co warto dopisać do istniejącego hasła. Hasło będące samym wyliczeniem z małą wartością dla tłumacza (np. klasy ASPRS) także rozdziel.
7. Nazw własnych nie tłumacz. Zakaz powoływania się na Esri/ArcGIS.
8. Przyjęte decyzje: feature = obiekt, item = element, constraint = ograniczenie, join = złączenie, datum = układ odniesienia, projection = odwzorowanie, select = zaznacz, choose = wybierz.

## Wynik
Lista, jedna pozycja na każde hasło z paczki:
```json
[{"en_stare": "undo / redo", "decyzja": "rozdziel | zostaw", "powod": "krótko, gdy zostaw",
  "hasla": [ {pełne hasło z tymi samymi 16 polami co na wejściu}, ... ],
  "scalic": [{"en": "istniejące hasło", "dopisek": "..."}]}]
```
Przy „zostaw” `hasla` jest pustą listą. Sprawdź na końcu Pythonem (`python -I -X utf8`): plik się parsuje, są wszystkie hasła, każde nowe ma te same pola co wejściowe, brak powtórzonych `en`, brak kolizji z istniejącymi, każdy adres URL z wejścia trafił do co najmniej jednego hasła albo jest wymieniony w podsumowaniu.

Odpowiedź końcowa: maks. 8 linii – ile rozdzielono i na ile haseł, co zostawiono, wątpliwości.
