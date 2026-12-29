# notification → powiadomienie (notification); komunikat tylko dla message

Status: **do dyskusji**, pewność: średnia. Rozbieżność z obecnym tłumaczeniem: tak (szac. 8 tekstów do poprawy).

Tekstów QGIS zawierających termin: **9** (eksport Transifex `qgis_pl_transifex_2026-12-07.ts`). Szukano wzorcem: `\bnotification(?:s|es|ed|d|ing)?\b`. Wzorzec łapie słowo, nie znaczenie, więc mogą tu być także inne użycia tego samego wyrazu.

Aby znaleźć tekst w Transifex, wklej go w filtr tekstowy edytora (w cudzysłowie).

| Tekst w QGIS (EN) | Obecne tłumaczenie (PL) | Gdzie w QGIS | Kod źródłowy |
|---|---|---|---|
| On Notification | Jeżeli komunikat | okno „Atrybuty akcji” → grupa „Lista akcji” | [qgsattributeactiondialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsattributeactiondialogbase.ui) |
| Refresh layer on notification | Odświeżaj warstwę po otrzymaniu wiadomości | okno „Właściwości warstwy” | [qgsvectorlayerpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsvectorlayerpropertiesbase.ui) |
| Execute if notification matches | Wykonaj, jeśli komunikat pasuje do wzoru | panel `QgsAttributeActionPropertiesDialogBase` → grupa „Tekst akcji” | [qgsattributeactionpropertiesdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsattributeactionpropertiesdialogbase.ui) |
| Notification message that will refresh the layer. | Komunikat, który odświeży warstwę. | okno „Właściwości warstwy” | [qgsvectorlayerpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsvectorlayerpropertiesbase.ui) |
| Content of the notification message sent by the provider (available only for actions triggered by provider notifications). | Zawartość komunikatu wysłanego przez dostawcę danych (dostępne tylko dla akcji wywoływanych przez komunikaty dostawcy). | kod: klasa `notification_message` | [qgsexpression.cpp](https://github.com/qgis/QGIS/blob/master/src/core/expression/qgsexpression.cpp#L976) |
| Check if only a specific message must refresh the layer (i.e. not all data source notifications) | Zaznacz, jeśli tylko specyficzny komunikat ma odświeżać warstwę (lub nie wszystkie komunikaty) | okno „Właściwości warstwy” | [qgsvectorlayerpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsvectorlayerpropertiesbase.ui) |
| If not empty, this will enable provider notification listening and the action will be executed when the notification message matched the specified value. | Włączy powiadamianie dostawcy i uruchomi akcję, gdy komunikat przyjmie określoną wartość. | okno „Atrybuty akcji” → grupa „Lista akcji” | [qgsattributeactiondialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsattributeactiondialogbase.ui) |
| Some data providers can notify QGIS (e.g. PostgreSQL) with a message. If this is the case for this layer's data provider, notification will refresh the layer. | Niektórzy dostawcy danych (np. PostgreSQL) mogą informować QGISa za pomocą komunikatów. Jeśli tak jest w przypadku dostawcy tej warstwy, komunikat odświeży warstwę. | okno „Właściwości warstwy” | [qgsvectorlayerpropertiesbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsvectorlayerpropertiesbase.ui) |
| If specified, listen to data source notification and performs action if notification message matches the specified value. E.g. to match message beginning with whatever use ^whatever | Jeśli określone, QGIS nasłuchuje komunikatów źródła danych i wykonuje działania jeśli komunikat pasuje do określonej wartości. Np. aby dopasować początek komunikatu do cokolwiek użyj ^cokolwiek | panel `QgsAttributeActionPropertiesDialogBase` → grupa „Tekst akcji” | [qgsattributeactionpropertiesdialogbase.ui](https://github.com/qgis/QGIS/blob/master/src/ui/qgsattributeactionpropertiesdialogbase.ui) |
