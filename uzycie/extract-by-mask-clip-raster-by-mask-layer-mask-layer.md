# extract by mask / clip raster by mask layer / mask layer → Przytnij raster do warstwy maski; maska; warstwa maski

Status: **do dyskusji**, pewność: niska. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **6** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bextract[\s\-]*by[\s\-]*mask(?:s|es|ed|d|ing)?\b|\bclip[\s\-]*raster[\s\-]*by[\s\-]*mask[\s\-]*layer(?:s|es|ed|d|ing)?\b|\bmask[\s\-]*layer(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Mask layer | Warstwa maski | kod: klasa `ClipRasterByMask` | — |
| Mask layer | Warstwa maski | kod: klasa `ClipVectorByMask` | — |
| Mask layer | Warstwa maski | okno „Kalkulator siatki” → grupa „Warstwa wynikowa” → grupa „Zasięg przestrzenny” | [qgsmeshcalculatordialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/mesh/qgsmeshcalculatordialogbase.ui) |
| Clip raster by mask layer | Przytnij raster do maski | kod: klasa `ClipRasterByMask` | — |
| Clip vector by mask layer | Przytnij wektor do maski | kod: klasa `ClipVectorByMask` | — |
| Match the extent of the clipped raster to the extent of the mask layer | Dopasuj zasięg przycinanego rastra do zasięgu warstwy maski | kod: klasa `ClipRasterByMask` | — |
