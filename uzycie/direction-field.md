# direction field → pole kierunku

Status: **do dyskusji**, pewność: wysoka. Bez rozbieżności z obecnym tłumaczeniem.

Tekstów QGIS zawierających termin: **5** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bdirection[\s\-]*field(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| Direction field | Pole kierunku | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmnetworkanalysisbase.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmnetworkanalysisbase.cpp#L62) |
| The string value in the direction field that indicates two-way traffic. | Wartość tekstowa w polu kierunku oznaczająca ruch dwukierunkowy. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmnetworkanalysisbase.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmnetworkanalysisbase.cpp#L78) |
| The string value in the direction field that indicates one-way traffic in the digitized direction. | Wartość tekstowa w polu kierunku oznaczająca ruch jednokierunkowy zgodny z kierunkiem digitalizacji. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmnetworkanalysisbase.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmnetworkanalysisbase.cpp#L68) |
| The string value in the direction field that indicates one-way traffic opposite to the digitized direction. | Wartość tekstowa w polu kierunku oznaczająca ruch jednokierunkowy przeciwny do kierunku digitalizacji. | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmnetworkanalysisbase.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmnetworkanalysisbase.cpp#L73) |
| This algorithm analyzes a network vector layer to identify data and topology errors that may affect network analysis tools (like shortest path). Optional checks include: 1. Validating the 'Direction' field to ensure all direction field values in the input laye… | Ten algorytm analizuje wektorową warstwę sieci w celu identyfikacji błędów danych i topologii, które mogą wpływać na narzędzia analizy sieci (takie jak wyznaczanie najkrótszej ścieżki). Opcjonalne sprawdzenia obejmują: 1. Sprawdzanie poprawności pola 'Kierunek… | Panel algorytmów Processing (nazwa, parametr lub opis algorytmu) | [qgsalgorithmvalidatenetwork.cpp](https://github.com/qgis/QGIS/blob/master/src/analysis/processing/qgsalgorithmvalidatenetwork.cpp#L77) |
