# session (restore session / remember windows between sessions) → sesja

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **16** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bsession(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Session ROLE | Rola sesji | okno „Utwórz nowe połączenie PostgreSQL” → grupa „Szczegóły połączenia” | [qgspgnewconnectionbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgspgnewconnectionbase.ui) |
| Clear Session | Wyczyść sesję | kod: klasa `QgsCodeEditor` | [qgscodeeditor.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/codeeditors/qgscodeeditor.cpp#L361) |
| Token session | Sesja tokenu | panel `QgsAuthOAuth2Edit` → karta „Konfiguruj” → grupa „Zaawansowane” | [qgsauthoauth2edit.ui](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/gui/qgsauthoauth2edit.ui) |
| Session cipher | Szyfr sesji | kod: klasa `QgsAuthSslImportDialog` | [qgsauthsslimportdialog.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/auth/qgsauthsslimportdialog.cpp#L238) |
| Ignore for Session | Ignoruj w trakcie tej sesji | okno „Podaj dane uwierzytelniające” (tekst ustawiany w kodzie) | [qgscredentialdialog.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgscredentialdialog.cpp#L69) |
| Wayland Session Detected | Wykryto sesję Wayland | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L2059) |
| Saved for session, until app is quit. | Zapisywane dla sesji, do zamknięcia aplikacji. | okno „Podaj dane uwierzytelniające” | [qgscredentialdialog.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgscredentialdialog.ui) |
| Remember editable layer status between sessions | Zapisz stan edycji warstw między sesjami | okno „Właściwości projektu” → grupa „Sposób edycji” | [qgsprojectpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsprojectpropertiesbase.ui) |
| Click on button to restore all tabs from last session. | Kliknij aby przywrócić wszystkie zakładki z poprzedniej sesji. | kod: klasa `PythonConsole` | — |
| Cached authentication configurations for session cleared | Konfiguracje uwierzytelniania zapomniane w tej sesji | kod programu (bez przypisanej klasy) | [qgsauthguiutils.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/auth/qgsauthguiutils.cpp#L263) |
| Wayland session detected: User experience will be degraded | Wykryto sesję Wayland: wrażenia użytkownika będą pogorszone | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L2053) |
| Remember attribute tables windows and docks between sessions | Zapisz stan tabeli atrybutów oraz paneli między sesjami | okno „Właściwości projektu” → grupa „Ustawienia główne” | [qgsprojectpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsprojectpropertiesbase.ui) |
| It is highly recommended that you switch to a traditional X11 session for an optimal user experience. | Wysoce zalecane jest przełączenie się na tradycyjną sesję X11 dla optymalnych wrażeń z użytkowania programu. | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L2067) |
| All requests for this connection will be automatically rejected for the duration of the current session | Wszystkie żądania tego połączenia będą automatycznie odrzucane w czasie trwania bieżącej sesji | okno „Podaj dane uwierzytelniające” (tekst ustawiany w kodzie) | [qgscredentialdialog.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/qgscredentialdialog.cpp#L70) |
| Running QGIS in a Wayland session will result in a degraded experience due to limitations in the underlying Qt library and current versions of the Wayland protocol. | Uruchamianie QGIS w sesji Wayland skutkuje pogorszonymi wrażeniami użytkownika z powodu ograniczeń w działaniu biblioteki Qt z aktualnymi wersjami protokołu Wayland. | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L2062) |
| This algorithm sets the encoding used for reading a layer's attributes. No permanent changes are made to the layer, rather it affects only how the layer is read during the current session. Changing the encoding is only supported for some vector layer data sour… | Algorytm ustawia kodowanie używane do odczytu atrybutów warstwy. W warstwie nie są wprowadzane żadne trwałe zmiany, ma to wpływ tylko na sposób odczytu warstwy podczas bieżącej sesji. Zmiana kodowania jest obsługiwana tylko w przypadku niektórych źródeł danych… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmsetlayerencoding.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmsetlayerencoding.cpp#L56) |
