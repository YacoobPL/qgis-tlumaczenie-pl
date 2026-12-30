# uninstall → odinstaluj; rzecz.: odinstalowanie

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **12** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\buninstall(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Uninstall Plugin | Odinstaluj wtyczkę | okno „Zarządzanie wtyczkami QGIS” | [qgspluginmanagerbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgspluginmanagerbase.ui) |
| Plugin uninstall failed | Odinstalowanie wtyczki nie powiodło się | kod: klasa `QgsPluginInstaller` | — |
| Uninstall (recommended) | Odinstaluj (zalecane) | kod: klasa `QgsPluginInstaller` | — |
| I will uninstall it later | Dziękuję, odinstaluję później | kod: klasa `QgsPluginInstaller` | — |
| Uninstall the selected plugin | Odinstaluj wybraną wtyczkę | okno „Zarządzanie wtyczkami QGIS” | [qgspluginmanagerbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgspluginmanagerbase.ui) |
| Plugin uninstalled successfully | Wtyczka odinstalowana pomyślnie | kod: klasa `QgsPluginInstaller` | — |
| This is a core plugin, so you can't uninstall it | To jest wtyczka zintegrowana z QGIS-em, więc odinstalowanie jest niedostępne | okno „Zarządzanie wtyczkami QGIS” (tekst ustawiany w kodzie) | [qgspluginmanager.cpp](https://github.com/qgis/QGIS/blob/master/src/app/pluginmanager/qgspluginmanager.cpp#L855) |
| g.extension.manage - Install or uninstall GRASS addons. | g.extension.manage - Zainstaluj lub odinstaluj dodatki GRASS. | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Are you sure you want to uninstall the following plugin? | Na pewno chcesz odinstalować tę wtyczkę? | kod: klasa `QgsPluginInstaller` | — |
| Do you want to uninstall this plugin now? If you're unsure, probably you would like to do this. | Czy chcesz od razu odinstalować tę wtyczkę? Jeśli nie masz pewności, co odpowiedzieć, prawdopodobnie chcesz :). | okno „Błąd wczytania wtyczki” | [qgsplugininstallerpluginerrorbase.ui](https://github.com/qgis/QGIS/blob/master/python/pyplugin_installer/qgsplugininstallerpluginerrorbase.ui) |
| The plugin seems to be invalid or have unfulfilled dependencies. It has been installed, but can't be loaded. If you really need this plugin, you can contact its author or QGIS users group and try to solve the problem. If not, you can just uninstall it. Here is… | Wtyczka wydaje się być uszkodzona albo jest zależna od modułów, które nie są zainstalowane. Wtyczka zainstalowała się, ale nie można jej wczytać. Jeśli jest Ci potrzebna, możesz skontaktować się z jej autorem lub listą dyskusyjną użytkowników programu QGIS i s… | okno „Błąd wczytania wtyczki” | [qgsplugininstallerpluginerrorbase.ui](https://github.com/qgis/QGIS/blob/master/python/pyplugin_installer/qgsplugininstallerpluginerrorbase.ui) |
| All Plugins On the left you see the list of all plugins available for your QGIS, both installed and available for download. Some plugins come with your QGIS installation while most of them are made available via the plugin repositories. You can temporarily ena… | Wszystkie wtyczki Lista wszystkich wtyczek dostępnych dla tej wersji QGIS, obejmująca zarówno te zainstalowane, jak i dostępne do pobrania. Niektóre z wtyczek są dostarczane z programem, lecz większość z nich udostępniana jest poprzez repozytorium wtyczek. Moż… | okno „Zarządzanie wtyczkami QGIS” (tekst ustawiany w kodzie) | [qgspluginmanager_texts.cpp](https://github.com/qgis/QGIS/blob/master/src/app/pluginmanager/qgspluginmanager_texts.cpp#L15) |
