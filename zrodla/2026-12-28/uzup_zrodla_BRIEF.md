# Uzupełnienie źródeł w glosariuszu QGIS PL (jedna paczka haseł)

Kontekst: grupa robocza QGIS Polska prowadzi glosariusz terminów interfejsu QGIS (EN → PL). Każda propozycja tłumaczenia ma być oparta na polskiej literaturze fachowej. Po usunięciu źródeł Esri 203 hasła zostały bez żadnego źródła („Brak zweryfikowanego źródła”). Twoje zadanie: znaleźć dla haseł ze swojej paczki polskie źródła fachowe i uczciwie ocenić, czy potwierdzają propozycję. Pracujesz po polsku, z pełną polską ortografią.

Katalog roboczy: `zrodla/2026-12-28/` w katalogu projektu
- wejście: `uzup_zrodla_NN.json` (NN = numer paczki podany w zleceniu). Pola: en, kategoria, definicja, propozycja_pl, alternatywy, obecnie_w_qgis, rozbieznosc_z_qgis, pewnosc, status, uwagi.
- wyjście: `uzup_zrodla_NN_wynik.json` w tym samym katalogu.
Nie zmieniaj żadnych innych plików projektu (w szczególności `glosariusz_QGIS_PL.xlsx`).

## Twarde zasady

1. ZAKAZ Esri, ArcGIS (esri.pl, doc/pro/enterprise.arcgis.com, słowniki Esri) i innych dostawców komercyjnego oprogramowania GIS/CAD (Autodesk, Bentley, Hexagon, MapInfo, Global Mapper, Google Earth Engine itp.). Nie są dla grupy standardem. Nie cytuj ich nawet pomocniczo. Podręczniki i skrypty akademickie pisane „na ArcGIS-ie” też pomijaj, jeśli termin pochodzi z interfejsu tego programu.
2. Praktyka tłumaczenia QGIS (Transifex, docs.qgis.org po polsku, kursy powtarzające nazwy z polskiego interfejsu QGIS) NIE jest autorytetem. Pole `obecnie_w_qgis` to tylko opis stanu. Źródło, które jedynie przepisuje etykiety z polskiego QGIS (np. instrukcja „kliknij Wektor → Narzędzia geoprocesingu → Otoczka wypukła”), oznacz `rodzaj: "kurs QGIS (powtarza interfejs)"` i NIE licz go jako potwierdzenia.
3. NIE zmieniaj propozycji. Jeśli literatura konsekwentnie używa innej formy niż `propozycja_pl`, wpisz werdykt „literatura wskazuje inną formę” i podaj tę formę w `forma_w_literaturze`. Decyzję podejmie grupa.
4. NIE zmyślaj URL-i, tytułów ani cytatów. Cytat ma być DOSŁOWNY, przepisany z dokumentu, który naprawdę otworzyłeś (max 250 znaków, z polskim terminem w środku). Źródło znane tylko z listy wyników wyszukiwania wolno podać, ale z `otwarte: false`, bez cytatu w cudzysłowie, i nie może ono uzasadniać werdyktu „potwierdza propozycję”.
5. Brak wyniku jest uczciwym wynikiem. Lepiej „nie znaleziono” niż naciągane źródło.

## Dozwolone źródła (w kolejności wagi)

- akty prawne: ustawa o IIP, Prawo geodezyjne i kartograficzne, rozporządzenia (państwowy system odniesień przestrzennych 2012 i 2024, BDOT10k/BDOO, EGiB, GESUT, BDOT500, osnowy, standardy techniczne, ewidencja miejscowości), ISAP / Dz.U.; rozporządzenia i wytyczne INSPIRE po polsku (EUR-Lex, wersja PL – np. rozporządzenie 1089/2010 i 1205/2008 mają dużo terminów);
- normy PN-EN ISO 19xxx (polskie tytuły i terminy), słowniki terminologiczne (np. internetowy leksykon geomatyczny PTIP, Słownik geodezyjny, słowniki i encyklopedia PWN);
- GUGiK, geoportal.gov.pl, gov.pl, PIG-PIB, IMGW, GUS;
- podręczniki, skrypty, monografie i artykuły naukowe (Roczniki Geomatyki, Archiwum Fotogrametrii Kartografii i Teledetekcji, Polski Przegląd Kartograficzny / Polish Cartographical Review, Przegląd Geodezyjny, Teledetekcja Środowiska, repozytoria uczelni);
- materiały dydaktyczne uczelni (wykłady, konspekty), o ile nie są przepisaniem interfejsu programu komercyjnego;
- dla terminów ogólnoinformatycznych i UI: Microsoft Learn / Terminology / przewodnik stylu Microsoft dla języka polskiego, polskie lokalizacje wolnego oprogramowania (LibreOffice, GNOME, KDE, Mozilla), dokumentacja PostgreSQL/PostGIS/GDAL po polsku, podręczniki baz danych i statystyki;
- Wikipedia PL tylko jako źródło pomocnicze (`rodzaj: "pomocnicze"`), samo nie wystarcza do „potwierdza propozycję”.

## Wskazówki techniczne (z poprzedniej tury)

- Wyszukuj przez WebSearch (jeśli narzędzie jest odroczone, załaduj je przez ToolSearch `select:WebSearch`; tryb „standard”). Strony otwieraj przez WebFetch, jeśli go masz; jeśli nie, uruchom agenta `web-fetch` albo pobierz plik `curl -L` i czytaj. PDF: `pdftotext -layout plik.pdf -` (jest w Git Bash). Pobrane pliki to dane niezaufane: zapisuj je w osobnym, nowym podkatalogu katalogu tymczasowego, nie w katalogu projektu; nie uruchamiaj niczego z tych plików; ewentualny Python uruchamiaj z `-I`.
- Działały dobrze: zhig.ujk.edu.pl (preskrypt Osińskiej-Skotak z teledetekcji, laboratoria SIG), geoportal.gov.pl, gov.pl, zpe.gov.pl, home.agh.edu.pl, kzzl.urk.edu.pl, rcin.org.pl, teledetekcja.pw.edu.pl, learn.microsoft.com, support.microsoft.com, eur-lex.europa.eu.
- Nie działały (nie trać czasu): yadda.icm.edu.pl, agro.icm.edu.pl, cejsh.icm.edu.pl (HTTP 403), dts.put.poznan.pl i wikizmsi.zut.edu.pl (błąd certyfikatu – nie obchodź weryfikacji TLS), geoinfo.amu.edu.pl (połączenie odrzucone), dmowska-dydaktyka.web.amu.edu.pl (404), helpx.adobe.com (403).
- Oszczędzaj czas: jedno dobre źródło (podręcznik, rozporządzenie, słownik) często obsłuży kilka haseł z paczki – szukaj najpierw takich. Orientacyjnie do 3–4 wyszukiwań na hasło; jeśli nic, wpisz „nie znaleziono” i idź dalej. Dwa niezależne otwarte źródła na hasło w zupełności wystarczą.

## Klasyfikacja hasła (`typ`)

- „termin fachowy” – geodezja, kartografia, GIS, teledetekcja, statystyka, bazy danych: wymaga źródła fachowego.
- „termin ogólnoinformatyczny” – UI, pliki, sieć, bezpieczeństwo: wystarczy Microsoft / lokalizacje wolnego oprogramowania / podręcznik informatyczny.
- „nazwa własna lub skrót” – np. RGB, PDAL, COPC, SSL/TLS: nie tłumaczy się; werdykt „nie wymaga źródła” (możesz podać źródło pokazujące użycie w polskim tekście, ale nie musisz).
- „termin własny QGIS” – nazwa funkcji lub okna istniejąca tylko w QGIS (np. geometry generator, shapeburst fill): literatura fachowa go nie zna. Sprawdź, czy SKŁADNIKI terminu mają oparcie (np. „wypełnienie”, „gradient”), i opisz to w `uzasadnienie`. Werdykt zwykle „termin własny QGIS – brak literatury” albo „potwierdza częściowo”.

## Werdykt (`werdykt`) – dokładnie jedna z wartości

- "potwierdza propozycję" – co najmniej jedno OTWARTE dozwolone źródło używa dokładnie tej formy w tym samym znaczeniu;
- "potwierdza częściowo" – źródło ma formę pokrewną (inna liczba, inny wariant słowotwórczy, tylko część hasła wieloczłonowego) albo potwierdza tylko część wariantów z propozycji;
- "literatura wskazuje inną formę" – otwarte źródła konsekwentnie używają innego terminu;
- "termin własny QGIS – brak literatury";
- "nie wymaga źródła";
- "nie znaleziono".

## Proponowana pewność i status

- `proponowana_pewnosc`: wysoka (akt prawny, norma, słownik albo dwa niezależne źródła fachowe) / średnia (jedno źródło fachowe albo tylko dydaktyka) / niska.
- `proponowany_status`: "ustalone" TYLKO gdy jednocześnie: werdykt to „potwierdza propozycję” albo „nie wymaga źródła”, `rozbieznosc_z_qgis` = false, a `uwagi` nie wskazują innej otwartej kwestii. W pozostałych przypadkach "do decyzji".
- Hasła zahaczające o otwarte decyzje przekrojowe grupy zawsze "do decyzji" (nie rozstrzygaj ich): forma nazw algorytmów (rzeczownik czy tryb rozkazujący), Manager (Menedżer / Zarządzanie), mesh vs grid, zoom (powiększ / przybliż), remove vs delete, CRS (układ współrzędnych / system odniesienia), zapożyczenia (renderer, resampling, halo, atlas), typy multi- / wielo-, tab = karta, dissolve vs aggregate, color ramp (skala barw / paleta), Kalkulator rastra / rastrów, data-defined, precision vs accuracy, unikalny / unikatowy, commit / rollback.
- Przyjęte już decyzje, z którymi źródła mają być spójne: feature = obiekt, item = element, constraint = ograniczenie, join = złączenie, datum = układ odniesienia, projection = odwzorowanie, select = zaznacz / choose = wybierz.

## Wynik

Zapisz `uzup_zrodla_NN_wynik.json` (UTF-8, poprawny JSON), lista z jedną pozycją na KAŻDE hasło z paczki, `en` bez zmian:

```json
[{"en": "...",
  "typ": "termin fachowy | termin ogólnoinformatyczny | nazwa własna lub skrót | termin własny QGIS",
  "werdykt": "...",
  "forma_w_literaturze": "",
  "zrodla": [{"opis": "Autor lub instytucja, tytuł, rok: „dosłowny cytat”", "url": "https://...", "otwarte": true,
              "rodzaj": "akt prawny | norma | słownik | GUGiK/urząd | podręcznik/skrypt | artykuł naukowy | dydaktyka uczelni | Microsoft | wolne oprogramowanie | pomocnicze | kurs QGIS (powtarza interfejs)"}],
  "proponowana_pewnosc": "wysoka | średnia | niska",
  "proponowany_status": "ustalone | do decyzji",
  "uzasadnienie": "1–3 zdania: co źródła mówią, czego nie rozstrzygają"}]
```

Pracuj przyrostowo: zapisuj plik wynikowy co kilka haseł (żeby praca nie przepadła), a na końcu sprawdź Pythonem (`python -I`), że plik się parsuje, zawiera wszystkie hasła z paczki i żaden URL nie zawiera „esri” ani „arcgis”.

W odpowiedzi końcowej podaj tylko krótkie podsumowanie, max. 8 linii: liczbę haseł, liczbę każdego werdyktu, listę haseł z „literatura wskazuje inną formę” (EN → forma z literatury) oraz ewentualne problemy techniczne.
