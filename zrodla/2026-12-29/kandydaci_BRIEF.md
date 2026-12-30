# Nowe hasła glosariusza z listy kandydatów (jedna paczka)

Kandydaci to częste w QGIS terminy, których nie ma w glosariuszu EN → PL. Opracuj z nich pełne hasła oparte na polskich źródłach. Pracujesz po polsku, z pełną ortografią.

Najpierw przeczytaj `zrodla/2026-12-28/uzup_zrodla_BRIEF.md`: obowiązują stamtąd twarde zasady 1, 2, 4 i 5 (m.in. całkowity zakaz Esri/ArcGIS i innych komercyjnych dostawców GIS/CAD; praktyka QGIS nie jest autorytetem; żadnych zmyślonych adresów ani cytatów), dozwolone źródła, wskazówki techniczne i lista decyzji przekrojowych grupy. Dawna zasada 3 tu nie obowiązuje: `wstepna_propozycja` jest tylko szkicem i możesz ją zmienić zgodnie z literaturą. Nie obowiązuje też dawny format wyniku ani status „ustalone”.

Katalog: `zrodla/2026-12-29/`. Wejście: `kandydaci_N.json` (liczby wariantów są przybliżone; przykłady: [EN, PL, miejsce w QGIS]) i `istniejace_hasla.json`. Wzór pełnych haseł: `dane/glosariusz.json` (tylko czytać). Pełny eksport tłumaczeń: `zrodla/2026-12-07/qgis_pl_transifex_2026-12-07.ts`. Wyjście: `kandydaci_N_wynik.json`. Nie zmieniaj innych plików. Pobrane strony trzymaj we własnym nowym katalogu tymczasowym poza projektem.

## Zasady
1. `en`: jeden termin na hasło, bez zlepków. Jeśli słowo ma w QGIS dwa różne znaczenia z różnymi odpowiednikami, zrób dwa hasła z dopiskiem znaczenia w nawiasie, np. „stream (hydrology)”, „stream (data)”. Hasła bez nawiasu wywołują ostrzeżenie przy innym tłumaczeniu, więc dawaj je tylko, gdy odpowiednik naprawdę obowiązuje ogólnie; dopuszczalne warianty wpisz w `alternatywy`.
2. Hasła zgodne z istniejącymi (np. band = kanał, precision = precyzja, anchor point = punkt zakotwiczenia, item = element). Kolizje i podobieństwa opisz w `uwagi`. Dubel istniejącego hasła odrzuć.
3. Sprawdź w eksporcie, jak termin jest naprawdę tłumaczony, i wpisz to w `obecnie_w_qgis` z liczbami, które policzyłeś. Rozjazdy: `rozbieznosc: true` i szacunek `teksty_do_poprawy`.
4. Dla każdego hasła znajdź 1–2 otwarte źródła. Terminy fachowe: źródło fachowe. Ogólnoinformatyczne: Microsoft albo wolne oprogramowanie. Cytat dosłowny w „”, max 250 znaków, z polskim terminem. Orientacyjnie do 3 wyszukiwań na hasło. Bez źródła: `zrodla: ["Nie znaleziono polskiego źródła fachowego (29.12.2026)."]`, pewność „niska” lub „średnia”.
5. `status`: „do potwierdzenia”, gdy otwarte źródło potwierdza propozycję i nic nie jest sporne; inaczej „do dyskusji”. O przyjęciu decyduje grupa.
6. Słowo, które nie jest terminem i nic nie daje tłumaczowi, możesz odrzucić z powodem, ale oszczędnie: grupa chce większego glosariusza.

`kategoria` – jedna z: Symbole, etykiety i wydruk | Projekt i aplikacja | Raster i chmury punktów | Geometria i wyrażenia | Edycja i interfejs | Bazy danych, formaty i usługi | Kartografia i wizualizacja | Sieci, GPS i czas | Analizy i Processing | Dane i geometria | Układy odniesienia i georeferencja.

## Wynik
```json
{"hasla": [{"en": "", "kategoria": "", "definicja": "", "propozycja_pl": "", "alternatywy": "", "obecnie_w_qgis": "",
  "zmiana_w_qgis": "nowe hasło", "rozbieznosc": false, "teksty_do_poprawy": null, "pewnosc": "wysoka | średnia | niska",
  "status": "do potwierdzenia | do dyskusji", "uwagi": "",
  "zrodla": [{"opis": "Autor lub instytucja, tytuł, rok: „dosłowny cytat”", "url": "https://...", "otwarte": true, "rodzaj": "jak w dawnej instrukcji"}],
  "decyzja_grupy": "", "uwagi_grupy": "", "nowe": true}],
 "odrzucone": [{"en": "", "powod": ""}]}
```
Gdy źródła brak, `zrodla` jest listą z jednym napisem. Zapisuj przyrostowo co kilka haseł. Na końcu sprawdź Pythonem (`python -I -X utf8`): plik się parsuje, każdy kandydat jest w `hasla` albo `odrzucone`, brak dubli z istniejącymi, żaden URL nie zawiera „esri” ani „arcgis”.

Odpowiedź końcowa: maks. 10 linii – liczby, zmienione względem szkicu propozycje (EN: szkic → propozycja), hasła bez źródła, problemy.
