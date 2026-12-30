# token → token

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **23** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\btoken(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Token | Token | panel `QgsAuthEsriTokenEdit` | [qgsauthesritokenedit.ui](https://github.com/qgis/QGIS/blob/master/src/auth/esritoken/gui/qgsauthesritokenedit.ui) |
| Tokens | Tokeny | kod: klasa `QgsAuthOAuth2Edit` | [qgsauthoauth2edit.cpp](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/gui/qgsauthoauth2edit.cpp#L88) |
| Token URL | URL tokenu | panel `QgsAuthOAuth2Edit` → karta „Konfiguruj” | [qgsauthoauth2edit.ui](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/gui/qgsauthoauth2edit.ui) |
| ESRI token | Token ESRI | kod: klasa `QgsAuthEsriTokenMethod` | [qgsauthesritokenmethod.cpp](https://github.com/qgis/QGIS/blob/master/src/auth/esritoken/core/qgsauthesritokenmethod.cpp#L39) |
| Token header | Nagłówek tokenu | panel `QgsAuthOAuth2Edit` → karta „Konfiguruj” → grupa „Zaawansowane” | [qgsauthoauth2edit.ui](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/gui/qgsauthoauth2edit.ui) |
| Token session | Sesja tokenu | panel `QgsAuthOAuth2Edit` → karta „Konfiguruj” → grupa „Zaawansowane” | [qgsauthoauth2edit.ui](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/gui/qgsauthoauth2edit.ui) |
| Refresh token URL | URL odświeżania tokenu | panel `QgsAuthOAuth2Edit` → karta „Konfiguruj” | [qgsauthoauth2edit.ui](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/gui/qgsauthoauth2edit.ui) |
| GitHub Access Token | Token dostępu GitHub | panel `QgsIdeOptionsWidgetBase` | [qgsideoptionswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsideoptionswidgetbase.ui) |
| Remove cached tokens | Usuń zapisane tokeny | kod: klasa `QgsAuthOAuth2Edit` | [qgsauthoauth2edit.cpp](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/gui/qgsauthoauth2edit.cpp#L89) |
| Token Response Field | Pole odpowiedzi z tokenem | panel `QgsAuthOAuth2Edit` → karta „Konfiguruj” → grupa „Zaawansowane” | [qgsauthoauth2edit.ui](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/gui/qgsauthoauth2edit.ui) |
| Extra token header(s) | Dodatkowe nagłówki tokenów | panel `QgsAuthOAuth2Edit` → karta „Konfiguruj” → grupa „Zaawansowane” | [qgsauthoauth2edit.ui](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/gui/qgsauthoauth2edit.ui) |
| JSON Web Token (*.jwt) | JSON Web Token (*.jwt) | kod: klasa `QgsAuthOAuth2Edit` | [qgsauthoauth2edit.cpp](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/gui/qgsauthoauth2edit.cpp#L601) |
| Token refresh error: %1 | Błąd odświeżania tokena: %1 | kod: klasa `QgsAuthOAuth2Method` | [qgsauthoauth2method.cpp](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/core/qgsauthoauth2method.cpp#L582) |
| Attempting token refresh… | Próba odświeżenia tokenu… | kod: klasa `QgsAuthOAuth2Method` | [qgsauthoauth2method.cpp](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/core/qgsauthoauth2method.cpp#L533) |
| Resource access token method | Metoda użycia tokenu dostępu do zasobu | panel `QgsAuthOAuth2Edit` → karta „Konfiguruj” → grupa „Zaawansowane” | [qgsauthoauth2edit.ui](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/gui/qgsauthoauth2edit.ui) |
| Token refresh FAILED: authcfg empty | Odświeżenie tokenu nie powiodło się: puste authcfg | kod: klasa `QgsAuthOAuth2Method` | [qgsauthoauth2method.cpp](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/core/qgsauthoauth2method.cpp#L546) |
| Token refresh FAILED: authcfg property invalid | Odświeżenie tokenu NIE POWIODŁO SIĘ: nieprawidłowa właściwość authcfg | kod: klasa `QgsAuthOAuth2Method` | [qgsauthoauth2method.cpp](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/core/qgsauthoauth2method.cpp#L539) |
| Background token refresh underway for authcfg: %1 | Trwa odświeżanie tokenu w tle dla authcfg: %1 | kod: klasa `QgsAuthOAuth2Method` | [qgsauthoauth2method.cpp](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/core/qgsauthoauth2method.cpp#L560) |
| GitHub personal access token must be generated (see IDE Options) | Należy wygenerować osobisty token dostępu GitHub (patrz Opcje IDE) | kod: klasa `QgsCodeEditorWidget` | [qgscodeeditorwidget.cpp](https://github.com/qgis/QGIS/blob/master/src/gui/codeeditors/qgscodeeditorwidget.cpp#L532) |
| Background token refresh FAILED for authcfg %1: could not get authenticator object | Odświeżenie tokenu w tle NIE POWIODŁO SIĘ dla authcfg %1: nie udało się uzyskać obiektu uwierzytelniającego | kod: klasa `QgsAuthOAuth2Method` | [qgsauthoauth2method.cpp](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/core/qgsauthoauth2method.cpp#L565) |
| These extra tokens will be included in the request headers sent to the resource when provided by the token endpoint | Te dodatkowe tokeny zostaną dołączone do nagłówków żądań wysyłanych do zasobu, jeśli zostaną przekazane przez punkt końcowy tokenów | panel `QgsAuthOAuth2Edit` → karta „Konfiguruj” → grupa „Zaawansowane” | [qgsauthoauth2edit.ui](https://github.com/qgis/QGIS/blob/master/src/auth/oauth2/gui/qgsauthoauth2edit.ui) |
| Secure Token from MapTiler Account Credentials | Bezpieczny token z danych uwierzytelniających konta MapTiler | panel `QgsAuthEsriTokenEdit` | [qgsauthmaptilerhmacsha256edit.ui](https://github.com/qgis/QGIS/blob/master/src/auth/maptiler_hmacsha256/gui/qgsauthmaptilerhmacsha256edit.ui) |
| Command to launch an external Python code editor. If empty, the default system editor will be used. Use the token &lt;file&gt; to insert the filename, &lt;line&gt; to insert line number, and &lt;col&gt; to insert the column number. For example: kate -l &lt;lin… | Polecenie uruchamiające zewnętrzny edytor kodu Pythona. Jeśli puste, zostanie użyty domyślny edytor systemowy. Użyj tokena &lt;file&gt; , aby wstawić nazwę pliku, &lt;line&gt; , aby wstawić numer wiersza, i &lt;col&gt; , aby wstawić numer kolumny. Na przykład:… | panel `SettingsDialogPythonConsole` → grupa „Zewnętrzny edytor” | [console_settings.ui](https://github.com/qgis/QGIS/blob/master/python/console/console_settings.ui) |
