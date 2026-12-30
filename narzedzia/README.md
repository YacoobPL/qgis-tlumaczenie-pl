# Narzędzia

Python 3 z pakietem `openpyxl`; do kontroli cytatów także `curl` i `pdftotext`.

## Codzienna praca

1. Zmiany wprowadza się w `dane/*.json` (albo w arkuszu, a potem `python narzedzia/importuj_z_xlsx.py`).
2. `python narzedzia/buduj.py` odtwarza z danych `glosariusz_QGIS_PL.xlsx` i `glosariusz_QGIS_PL_transifex.csv`, a `python narzedzia/strona.py` – dane strony glosariusza (`docs/dane/`). Strona publikuje się sama po wysłaniu zmian do gałęzi `main`.
3. Po nowym eksporcie z Transifex: `python narzedzia/kolejka_decyzji.py <plik.ts>` i `python narzedzia/lista_robot.py <plik.ts> lista_robot/<nazwa>.csv` oraz `python -I narzedzia/uzycia.py <plik.ts> <katalog_zrodel_QGIS>`, a na końcu ponownie `buduj.py` i `strona.py`.

| Skrypt | Co robi |
|---|---|
| `buduj.py [katalog]` | Dane JSON → arkusz xlsx (wszystkie arkusze, legenda z licznikami) i CSV dla Transifex. |
| `importuj_z_xlsx.py [plik.xlsx]` | Arkusz xlsx → dane JSON. Do użycia, gdy ktoś uzupełnił arkusz w Excelu, np. kolumny „Decyzja grupy”. |
| `kolejka_decyzji.py <plik.ts>` | Liczy w eksporcie Transifex warianty tłumaczeń dla decyzji przekrojowych i zapisuje `decyzje/kolejka_decyzji.md`. Wzorce są na górze pliku. |
| `strona.py` | Buduje dane strony glosariusza: `docs/dane/glosariusz.json` i `docs/dane/decyzje.json`. Sama strona (`docs/index.html`, `docs/styl.css`, `docs/app.js`) jest pisana ręcznie. Podgląd lokalny: `python -m http.server --directory docs`. |
| `uzycia.py <plik.ts> [katalog_zrodel_QGIS]` | Buduje `uzycie/*.md`, `docs/dane/uzycie/*.json` (listy użyć na stronie) i `dane/uzycia_indeks.json`: gdzie każdy termin występuje w QGIS. Uruchamiać `python -I`, a po nim `buduj.py` (kolumna z linkami w arkuszu). Ścieżki w interfejsie pochodzą z plików `.ui`; wystarczy rzadki klon: `git clone --depth 1 --filter=blob:none --sparse https://github.com/qgis/QGIS && git -C QGIS sparse-checkout set src/ui src/plugins python/plugins/processing/ui python/plugins/db_manager python/plugins/MetaSearch/ui python/console` (poza tym repozytorium). Ręczne poprawki wzorców: `dane/wzorce_uzyc.json`. |
| `lista_robot.py <plik.ts> <wyjscie.csv>` | Teksty z eksportu Transifex łamiące przyjęte reguły (item, constraint, join, datum, projection, feature). Reguły są na górze pliku. |
| `sprawdz_cytaty.py <katalog_wynikow> <katalog_pobran> [wyjscie.json]` | Pobiera każde źródło oznaczone jako otwarte i sprawdza, czy cytat występuje w dokumencie. Uruchamiać `python -I`; katalog pobrań poza repozytorium (pliki z sieci są niezaufane). |
| `rozdziel_i_dodaj.py [--zapisz]` | Jednorazowe (29.12.2026): rozdzieliło zlepione hasła i dodało kandydatów z `zrodla/2026-12-29/`. Nie uruchamiać ponownie na zmienionym glosariuszu. |

## Skrypty jednorazowe (zapis tego, jak powstało uzupełnienie źródeł z 28.12.2026)

`paczki.py` (podział haseł bez źródła na paczki dla agentów badawczych), `scal.py` (scalenie wyników, kontroli cytatów i korekt z arkuszem sprzed uzupełnienia), `waliduj.py` (porównanie arkusza przed i po). Zasady badań są w `zrodla/2026-12-28/uzup_zrodla_BRIEF.md` i `uzup_zrodla_r2_BRIEF.md`.
