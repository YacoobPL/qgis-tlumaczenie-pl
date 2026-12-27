# Kolejka decyzji przekrojowych

Plik generowany skryptem `narzedzia/kolejka_decyzji.py` z `dane/decyzje_przekrojowe.json` i eksportu Transifex `qgis_pl_transifex_2026-12-07.ts` (36514 przetłumaczonych tekstów). Nie edytować ręcznie.

Decyzje są ułożone od tej, która dotyczy największej liczby tekstów. Liczby są orientacyjne: skrypt szuka słów w tekście angielskim i rdzeni w polskim tłumaczeniu, więc łapie także inne znaczenia tego samego słowa. Pokazują skalę, a nie dokładną listę poprawek.

| Nr | Zagadnienie | Tekstów z terminem | Decyzja grupy |
|---|---|---|---|
| 1 | select vs choose | 1214 | — |
| 2 | Remove vs Delete | 967 | — |
| 3 | CRS | 433 | — |
| 4 | mesh vs grid | 423 | — |
| 5 | feature vs item | 317 | — |
| 6 | Zapożyczenia | 231 | — |
| 7 | Typy multi | 216 | — |
| 8 | Zoom | 186 | — |
| 9 | unikalny vs unikatowy | 139 | — |
| 10 | Dissolve vs Aggregate | 130 | — |
| 11 | precision | 94 | — |
| 12 | color ramp: skala barw vs paleta | 80 | — |
| 13 | tab vs bookmark | 55 | — |
| 14 | Manager | 47 | — |
| 15 | data-defined | 37 | — |
| 16 | commit / rollback | 34 | — |
| 17 | Raster calculator | 10 | — |
| 18 | Forma nazw algorytmów Processing | nie policzono | — |
| 19 | Wielkie litery | nie policzono | — |

## 1. select vs choose

**Problem.** Zaznacz/zaznaczenie dla obiektów, wierszy i elementów; wybierz/wybór dla plików, opcji, warstw, układów.

**Warianty.** Przyjąć regułę (zgodna z przewodnikiem stylu Microsoft)

**Uwagi.** Ok. 249 wystąpień do przejrzenia.

**Stan w tłumaczeniu dziś:**

| Termin EN | Tekstów | Jak jest przetłumaczone |
|---|---|---|
| select | 1140 | wybierz / wybór: 639; zaznacz-: 415; inne tłumaczenie: 75; zaznacz- + wybierz / wybór: 11 |
| choose | 74 | wybierz / wybór: 56; inne tłumaczenie: 11; wybierz / wybór + zaznacz-: 5; zaznacz-: 2 |

**Decyzja grupy:** brak

## 2. Remove vs Delete

**Problem.** Oba „Usuń”, a Delete Layer kasuje dane w źródle.

**Warianty.** Doprecyzować: „Usuń z projektu” vs „Usuń trwale / ze źródła danych”

**Uwagi.** Ryzyko utraty danych przez użytkownika.

**Stan w tłumaczeniu dziś:**

| Termin EN | Tekstów | Jak jest przetłumaczone |
|---|---|---|
| remove | 533 | usuń / usuwanie: 512; inne tłumaczenie: 21 |
| delete | 434 | usuń / usuwanie: 412; inne tłumaczenie: 19; skasuj / kasowanie: 2; usuń / usuwanie + skasuj / kasowanie: 1 |

**Decyzja grupy:** brak

## 3. CRS

**Problem.** „Układ współrzędnych” w UI vs ściśle wg rozporządzenia 2012: „system odniesienia” (CRS) i „układ odniesienia” (datum).

**Warianty.** A) zostawić „układ współrzędnych”; B) „system odniesienia przestrzennego”

**Uwagi.** Nigdy „układ odniesienia” dla CRS — to datum.

**Stan w tłumaczeniu dziś:**

| Termin EN | Tekstów | Jak jest przetłumaczone |
|---|---|---|
| CRS | 433 | układ współrzędnych: 393; CRS (skrót): 16; układ współrzędnych + CRS (skrót): 13; inne tłumaczenie: 10; układ współrzędnych + układ odniesienia: 1 |

**Decyzja grupy:** brak

## 4. mesh vs grid

**Problem.** Oba tłumaczone jako „siatka”.

**Warianty.** A) mesh = siatka, grid = siatka (współrzędnych/kilometrowa/kartograficzna) z doprecyzowaniem; B) mesh = siatka nieregularna / siatka obliczeniowa

**Uwagi.** Kolizja widoczna w Processing i we właściwościach warstw.

**Stan w tłumaczeniu dziś:**

| Termin EN | Tekstów | Jak jest przetłumaczone |
|---|---|---|
| mesh | 199 | siatka: 185; mesh (bez tłumaczenia): 10; inne tłumaczenie: 4 |
| grid | 224 | siatka: 209; inne tłumaczenie: 10; grid (bez tłumaczenia): 4; siatka + grid (bez tłumaczenia): 1 |

**Decyzja grupy:** brak

## 5. feature vs item

**Problem.** feature = obiekt (warstwy), item = element (wydruku, legendy, listy). Dziś ok. 100 „item” przetłumaczono jako „obiekt”.

**Warianty.** Przyjąć regułę bez wyjątków

**Uwagi.** Rekomendacja zgodna od dwóch agentów.

**Stan w tłumaczeniu dziś:**

| Termin EN | Tekstów | Jak jest przetłumaczone |
|---|---|---|
| item | 317 | element: 165; obiekt: 98; inne tłumaczenie: 50; element + pozycja: 2; pozycja: 1; element + obiekt: 1 |

**Decyzja grupy:** brak

## 6. Zapożyczenia

**Problem.** renderer, resampling, Georeferencer, Halo, Atlas.

**Warianty.** Ustalić, które zapożyczenia zostają

**Uwagi.** Propozycje: resampling → przepróbkowanie; renderer → typ symbolizacji w UI.

**Stan w tłumaczeniu dziś:**

| Termin EN | Tekstów | Jak jest przetłumaczone |
|---|---|---|
| renderer | 54 | inne tłumaczenie: 37; renderer: 8; renderer + styl / symbolizacja: 5; styl / symbolizacja: 4 |
| resampling | 48 | przepróbkowanie: 36; inne tłumaczenie: 8; resampling: 4 |
| halo | 4 | halo: 3; otoczka / obwódka: 1 |
| atlas | 125 | atlas: 123; inne tłumaczenie: 2 |

**Decyzja grupy:** brak

## 7. Typy multi

**Problem.** Akty prawne (BDOT500, GESUT) i standard LP: multipunkt / multilinia / multipoligon; QGIS: wielopunkt / wielolinia / wielopoligon.

**Warianty.** A) multi- (zgodnie z prawem); B) wielo- (obecny stan QGIS)

**Uwagi.** Decyzja dla całej rodziny typów naraz.

**Stan w tłumaczeniu dziś:**

| Termin EN | Tekstów | Jak jest przetłumaczone |
|---|---|---|
| multi… | 216 | wielo-: 127; multi-: 59; multi- + wielo-: 29; inne tłumaczenie: 1 |

**Decyzja grupy:** brak

## 8. Zoom

**Problem.** Mieszają się powiększ/pomniejsz i przybliż/oddal.

**Warianty.** Ujednolicić na Powiększ/Pomniejsz

**Uwagi.** Rekomendacja agenta: powiększ/pomniejsz.

**Stan w tłumaczeniu dziś:**

| Termin EN | Tekstów | Jak jest przetłumaczone |
|---|---|---|
| zoom | 186 | powiększ / pomniejsz: 103; przybliż / oddal: 36; zoom (bez tłumaczenia): 22; inne tłumaczenie: 18; powiększ / pomniejsz + zoom (bez tłumaczenia): 5; powiększ / pomniejsz + przybliż / oddal: 2 |

**Decyzja grupy:** brak

## 9. unikalny vs unikatowy

**Problem.** Oba w użyciu (unique values, unique constraint).

**Warianty.** Wybrać jedną formę

**Uwagi.** Słowniki dopuszczają oba; chodzi o spójność.

**Stan w tłumaczeniu dziś:**

| Termin EN | Tekstów | Jak jest przetłumaczone |
|---|---|---|
| unique | 139 | unikalny: 110; inne tłumaczenie: 18; unikatowy: 11 |

**Decyzja grupy:** brak

## 10. Dissolve vs Aggregate

**Problem.** Oba algorytmy istnieją w Processing; Dissolve = „Agreguj”, Aggregate = „Agregacja”.

**Warianty.** A) Dissolve = Scal według atrybutu / Rozpuść granice; B) Aggregate = Agreguj obiekty, Dissolve zostaje

**Uwagi.** Kolizja nazw zgłoszona przez dwóch agentów.

**Stan w tłumaczeniu dziś:**

| Termin EN | Tekstów | Jak jest przetłumaczone |
|---|---|---|
| dissolve | 33 | agreguj / agregacja: 27; złącz / scal / połącz: 3; inne tłumaczenie: 2; agreguj / agregacja + złącz / scal / połącz: 1 |
| aggregate | 97 | agreguj / agregacja: 56; inne tłumaczenie: 35; agreguj / agregacja + złącz / scal / połącz: 6 |

**Decyzja grupy:** brak

## 11. precision

**Problem.** „precyzja” vs „dokładność” (accuracy).

**Warianty.** precision = precyzja; accuracy = dokładność

**Uwagi.** Sprawa także dla pól i współrzędnych.

**Stan w tłumaczeniu dziś:**

| Termin EN | Tekstów | Jak jest przetłumaczone |
|---|---|---|
| precision | 52 | dokładność: 39; inne tłumaczenie: 7; precyzja: 6 |
| accuracy | 42 | dokładność: 34; inne tłumaczenie: 8 |

**Decyzja grupy:** brak

## 12. color ramp: skala barw vs paleta

**Problem.** Glosariusz: skala barw; QGIS: ok. 70× „paleta kolorów”, a „paleta” to też raster paletowy.

**Warianty.** A) skala barw; B) gradient kolorów; C) zostawić paletę kolorów

**Uwagi.** Duża liczba tekstów do zmiany.

**Stan w tłumaczeniu dziś:**

| Termin EN | Tekstów | Jak jest przetłumaczone |
|---|---|---|
| color ramp | 80 | paleta (kolorów): 75; gradient: 2; paleta (kolorów) + gradient: 2; inne tłumaczenie: 1 |

**Decyzja grupy:** brak

## 13. tab vs bookmark

**Problem.** tab = karta (LibreOffice, Mozilla, GTK, Qt); bookmark = zakładka. Dziś tab to w QGIS 19× „zakładka”.

**Warianty.** Przyjąć: tab = karta

**Uwagi.** Rozwiązuje kolizję z zakładkami przestrzennymi.

**Stan w tłumaczeniu dziś:**

| Termin EN | Tekstów | Jak jest przetłumaczone |
|---|---|---|
| tab | 55 | inne tłumaczenie: 39; zakładka: 15; karta: 1 |

**Decyzja grupy:** brak

## 14. Manager

**Problem.** Dziś „Zarządzanie …” (Zarządzanie wtyczkami, Zarządzanie źródłami danych). Propozycje: „Menedżer …”.

**Warianty.** A) Menedżer …; B) Zarządzanie …

**Uwagi.** Dotyczy wielu okien; decyzja dla wszystkich naraz.

**Stan w tłumaczeniu dziś:**

| Termin EN | Tekstów | Jak jest przetłumaczone |
|---|---|---|
| manager | 47 | Zarządzanie / Zarządzaj: 34; Menedżer: 8; inne tłumaczenie: 5 |

**Decyzja grupy:** brak

## 15. data-defined

**Problem.** Obecnie „oparte na danych”; alternatywa „definiowany danymi”.

**Warianty.** Wybrać jedną formę dla setek przycisków nadpisania

**Uwagi.** Dotyczy przycisku data-defined override w całej aplikacji.

**Stan w tłumaczeniu dziś:**

| Termin EN | Tekstów | Jak jest przetłumaczone |
|---|---|---|
| data-defined | 37 | oparte na danych: 23; inne tłumaczenie: 8; definiowane danymi: 5; zależne od danych: 1 |

**Decyzja grupy:** brak

## 16. commit / rollback

**Problem.** commit = zatwierdź, rollback = wycofaj (Undo = cofnij).

**Warianty.** Przyjąć regułę

**Uwagi.** Kolizja z Cofnij.

**Stan w tłumaczeniu dziś:**

| Termin EN | Tekstów | Jak jest przetłumaczone |
|---|---|---|
| commit | 22 | zatwierdź: 16; inne tłumaczenie: 6 |
| rollback | 12 | cofnij: 6; inne tłumaczenie: 3; wycofaj: 3 |

**Decyzja grupy:** brak

## 17. Raster calculator

**Problem.** „Kalkulator rastra” (QGIS) vs „Kalkulator rastrów” (glosariusz).

**Warianty.** Wybrać jedną formę

**Uwagi.** Drobne, ale widoczne.

**Stan w tłumaczeniu dziś:**

| Termin EN | Tekstów | Jak jest przetłumaczone |
|---|---|---|
| raster calculator | 10 | Kalkulator rastra: 10 |

**Decyzja grupy:** brak

## 18. Forma nazw algorytmów Processing

**Problem.** Obecnie i w propozycjach mieszają się rzeczowniki (Bufor, Iloczyn, Suma, Różnica) i czasowniki (Przytnij, Agreguj, Uprość, Wygładź).

**Warianty.** A) rzeczowniki wszędzie (Bufor, Przycięcie, Agregacja); B) tryb rozkazujący wszędzie (Buforuj, Przytnij, Agreguj); C) mieszanie, ale stała, zamknięta lista nazw

**Uwagi.** Najwięcej wpływu na spójność Processing; dotyczy kilkuset nazw.

Stan w tłumaczeniu: nie da się policzyć prostym wzorcem (zagadnienie dotyczy formy, nie jednego słowa).

**Decyzja grupy:** brak

## 19. Wielkie litery

**Problem.** Etykiety UI: wielka litera tylko na początku. W glosariuszu terminy pisane małą literą, chyba że to nazwa własna/skrót.

**Warianty.** Przyjąć regułę

**Uwagi.** W arkuszu część propozycji ma wielką literę (forma etykiety) — do ujednolicenia.

Stan w tłumaczeniu: nie da się policzyć prostym wzorcem (zagadnienie dotyczy formy, nie jednego słowa).

**Decyzja grupy:** brak
