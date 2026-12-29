# brightness → jasność

Status: **do potwierdzenia**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **11** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bbrightness(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Brightness | Jasność | okno „Właściwości warstwy rastrowej” → grupa „Wyświetlanie warstwy” | [qgsrasterlayerpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsrasterlayerpropertiesbase.ui) |
| Brightness | Jasność | panel `QgsRendererRasterPropsWidgetBase` → grupa „Wyświetlanie warstwy” | [qgsrendererrasterpropswidgetbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsrendererrasterpropswidgetbase.ui) |
| Brightness | Jasność | panel `WidgetColorEffect` | [widget_coloreffects.ui](https://github.com/qgis/QGIS/blob/master/src/ui/effects/widget_coloreffects.ui) |
| Decrease Brightness | Przyciemnij | Okno główne QGIS → pasek narzędzi „Raster” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Increase Brightness | Rozjaśnij | Okno główne QGIS → pasek narzędzi „Raster” | [qgisapp.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgisapp.ui) |
| Cropping intensity (upper brightness level) | Natężenie przycinania (górny poziom jasności) | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Preserve relative colors, adjust brightness only | Zachowaj względne kolory, dostosuj tylko jasność | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| To change brightness or contrast, you need to have a raster layer selected. | Aby zmienić jasność lub kontrast, musi być wybrana warstwa rastrowa. | kod: klasa `QgisApp` | [qgisapp.cpp](https://github.com/qgis/QGIS/blob/master/src/app/qgisapp.cpp#L13049) |
| Calculates Top of Atmosphere Radiance/Reflectance/Brightness Temperature from ASTER DN. | Oblicza radiancję/współczynnik odbicia/temperaturę jasnościową na górnej granicy atmosfery na podstawie wartości DN z sensora ASTER. | Panel algorytmów → dostawca GRASS (nazwa lub opis algorytmu) | — |
| Adjusts the overall brightness of the 3D scene. A value of 0.0 leaves the original brightness unchanged. Positive values will brighten the scene, while negative values will darken it. | Reguluje ogólną jasność sceny 3D. Wartość 0,0 pozostawia pierwotną jasność bez zmian. Wartości dodatnie rozjaśniają scenę, a ujemne ją przyciemniają. | okno „Konfiguruj renderowanie mapy 3D” → grupa „Korekcja kolorów” | [map3dconfigwidget.ui](https://github.com/qgis/QGIS/blob/master/src/ui/3d/map3dconfigwidget.ui) |
| an integer corresponding to the darkening factor: if the factor is greater than 100, this function returns a darker color (e.g., setting factor to 200 returns a color that is half the brightness); if the factor is less than 100, the return color is lighter, bu… | liczba całkowita określająca współczynnik przyciemnienia: jeśli współczynnik jest większy niż 100, funkcja zwraca ciemniejszy kolor (np. ustawienie współczynnika na 200 daje kolor o połowę mniejszej jasności); jeśli współczynnik jest mniejszy niż 100, zwracany… | Kreator wyrażeń (lista funkcji i ich pomoc) | — |
