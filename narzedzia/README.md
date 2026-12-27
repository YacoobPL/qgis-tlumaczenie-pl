# Narzędzia

Python 3 z pakietem `openpyxl`; do kontroli cytatów także `curl` i `pdftotext`.

## Codzienna praca

1. Zmiany wprowadza się w `dane/*.json` (albo w arkuszu, a potem `python narzedzia/importuj_z_xlsx.py`).
2. `python narzedzia/buduj.py` odtwarza z danych `glosariusz_QGIS_PL.xlsx` i `glosariusz_QGIS_PL_transifex.csv`.
3. Po nowym eksporcie z Transifex: `python narzedzia/kolejka_decyzji.py <plik.ts>` i `python narzedzia/lista_robot.py <plik.ts> lista_robot/<nazwa>.csv`.

| Skrypt | Co robi |
|---|---|
| `buduj.py [katalog]` | Dane JSON → arkusz xlsx (wszystkie arkusze, legenda z licznikami) i CSV dla Transifex. |
| `importuj_z_xlsx.py [plik.xlsx]` | Arkusz xlsx → dane JSON. Do użycia, gdy ktoś uzupełnił arkusz w Excelu, np. kolumny „Decyzja grupy”. |
| `kolejka_decyzji.py <plik.ts>` | Liczy w eksporcie Transifex warianty tłumaczeń dla decyzji przekrojowych i zapisuje `decyzje/kolejka_decyzji.md`. Wzorce są na górze pliku. |
| `lista_robot.py <plik.ts> <wyjscie.csv>` | Teksty z eksportu Transifex łamiące przyjęte reguły (item, constraint, join, datum, projection, feature). Reguły są na górze pliku. |
| `sprawdz_cytaty.py <katalog_wynikow> <katalog_pobran> [wyjscie.json]` | Pobiera każde źródło oznaczone jako otwarte i sprawdza, czy cytat występuje w dokumencie. Uruchamiać `python -I`; katalog pobrań poza repozytorium (pliki z sieci są niezaufane). |

## Skrypty jednorazowe (zapis tego, jak powstało uzupełnienie źródeł z 28.12.2026)

`paczki.py` (podział haseł bez źródła na paczki dla agentów badawczych), `scal.py` (scalenie wyników, kontroli cytatów i korekt z arkuszem sprzed uzupełnienia), `waliduj.py` (porównanie arkusza przed i po). Zasady badań są w `zrodla/2026-12-28/uzup_zrodla_BRIEF.md` i `uzup_zrodla_r2_BRIEF.md`.
