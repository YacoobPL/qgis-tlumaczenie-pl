# revert (project) → Przywróć (zapisaną wersję)

Status: **do potwierdzenia**, pewność: wysoka. Rozbieżność z obecnym tłumaczeniem: tak (szac. 3 tekstów do poprawy).

Tekstów QGIS zawierających termin: **4** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\brevert(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Revert… | Przywróć stan projektu… | Okno główne QGIS → menu „Projekt” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Revert Project | Przywróć zapisany stan projektu | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L6616) |
| Revert Project to Saved Version | Przywróć projekt do zapisanej wersji | Okno główne QGIS → menu „Projekt” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Your JSON was invalid and has been reverted back to the last valid edit or the original data | Twój JSON był nieprawidłowy i został przywrócony do ostatniej prawidłowej zmiany lub do oryginalnych danych | kod: klasa `QgsTextEditWrapper` | [qgstexteditwrapper.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/editorwidgets/qgstexteditwrapper.cpp#L230) |
