# Текст
ПОСТАНОВЛЕНИЕ МИНИСТЕРСТВА ПО НАЛОГАМ И СБОРАМ РЕСПУБЛИКИ БЕЛАРУСЬ
На основании абзацев шестого-восьмого пункта 149, абзацев девятого- одиннадцатого части первой пункта 162, абзаца седьмого части первой пункта 163 Правил автомобильных перевозок пассажиров, утвержденных постановлением Совета Министров Республики Беларусь от 30 июня 2008 г. № 972, подпункта 5.6 пункта 5 Положения о Министерстве по налогам и сборам Республики Беларусь, утвержденного постановлением Совета Министров Республики Беларусь от 31 октября 2001 г. № 1592, Министерство по налогам и сборам Республики Беларусь ПОСТАНОВЛЯЕТ:
1. Утвердить: структуру и формат информации о выполненных автомобильных перевозках пассажиров в нерегулярном сообщении (прилагается); структуру и формат информации о выполненных автомобильных перевозках пассажиров автомобилями-такси (прилагается);
структуру и формат информации о выполненных автомобильных перевозках пассажиров автомобилями-такси, заказанных с использованием электронной информационной системы, представляемой владельцем данной системы (прилагается).
2. Информация, указанная в пункте 1 настоящего постановления, представляется в виде электронного документа в формате XML-документа. 3. Настоящее постановление вступает в силу с 1 апреля 2024 г.
СТРУКТУРА И ФОРМАТ информации о выполненных автомобильных перевозках пассажиров в нерегулярном сообщении
УТВЕРЖДЕНО Постановление Министерства по налогам и сборам Республики Беларусь 22.12.2023 № 38
Таблица 1
№ п/п
Описание элемента
1 Корневой элемент
//Атрибуты:
1.1 Версия документа
1.2 Тип документа
1.3 Код инспекции Министерства по налогам и сборам (далее - инспекция МНС)
1.4 Учетный номер плательщика
(далее - УНП) (при наличии), представившего документ
1.5 Период представляемых сведений
1.6 Год, за который представляются сведения
1.7 Тип периодичности представления сведений
Элемент XML-документа TaxiIrregularReportXML version type kodIMNS
UNP period year term_type
Тип Обязаданных тельный да int да string да string да string да int да int да int да
1.8 Признак внесения изменений и (или) isAdditions дополнений в представленные сведения
//Поля:
2 Дата представления сведений
TaxiIrregularReport_v1_f000
3 Наименование инспекции МНС
TaxiIrregularReport_v1_f002
4 Полное наименование юридического TaxiIrregularReport_v1_f003 лица (фамилия, собственное имя, отчество (если таковое имеется) индивидуального предпринимателя)
5 Информация о перевозках:
TaxiIrregularReport_v1_row
5.1 УНП (при наличии) субъекта
TaxiIrregularReport_v1_row/ хозяйствования, получившего заказ TaxiIrregularReport_v1_row_f01 на перевозку пассажиров в нерегулярном сообщении
5.2 Наименование юридического лица, TaxiIrregularReport_v1_row/
(фамилия, собственное имя, отчество TaxiIrregularReport_v1_row_f02
(если таковое имеется) индивидуального предпринимателя), получившего заказ на перевозку пассажиров в нерегулярном сообщении
5.3 Государственный регистрационный TaxiIrregularReport_v1_row/ знак автомобиля*
TaxiIrregularReport_v1_row_f03
5.4 Марка (модель) автомобиля
TaxiIrregularReport_v1_row/
TaxiIrregularReport_v1_row_f04
5.5 Фамилия, собственное имя, отчество TaxiIrregularReport_v1_row/
(если таковое имеется) водителя, TaxiIrregularReport_v1_row_f05 осуществившего перевозку пассажиров
5.6 Сведения о заказчике. УНП (при TaxiIrregularReport_v1_row/ наличии)
TaxiIrregularReport_v1_row_f06
5.7 Сведения о заказчике. Наименование TaxiIrregularReport_v1_row/ юридического лица, фамилия,
TaxiIrregularReport_v1_row_f07 собственное имя, отчество (если таковое имеется) индивидуального предпринимателя или физического лица
5.8 Сведения о заказчике. Количество TaxiIrregularReport_v1_row/ перевезенных пассажиров
TaxiIrregularReport_v1_row_f08
5.9 Дата автомобильной перевозки
TaxiIrregularReport_v1_row/
TaxiIrregularReport_v1_row_f09
5.10 Маршрут автомобильной перевозки TaxiIrregularReport_v1_row/
TaxiIrregularReport_v1_row_f10
5.11 Номер и дата договора фрахтования. TaxiIrregularReport_v1_row/
Номер
TaxiIrregularReport_v1_row_f19
5.12 Номер и дата договора фрахтования. TaxiIrregularReport_v1_row/
Дата
TaxiIrregularReport_v1_row_f20
5.13 Стоимость исполненных заказов, TaxiIrregularReport_v1_row/ рублей. Всего, в том числе:
TaxiIrregularReport_v1_row_f11
5.14 Стоимость исполненных заказов, TaxiIrregularReport_v1_row/ рублей. За наличный расчет
TaxiIrregularReport_v1_row_f12
5.15 Стоимость исполненных заказов, TaxiIrregularReport_v1_row/ рублей. За безналичный расчет
TaxiIrregularReport_v1_row_f13
5.16 Отменено (не исполнено) заказов, TaxiIrregularReport_v1_row/ всего
TaxiIrregularReport_v1_row_f14
5.17 Отменено (не исполнено) заказов. TaxiIrregularReport_v1_row/
В том числе оплата которых должна TaxiIrregularReport_v1_row_f15 была осуществляться за безналичный расчет
5.18 Стоимость отмененных
TaxiIrregularReport_v1_row/
(неисполненных) заказов, рублей. TaxiIrregularReport_v1_row_f16
Всего boolean нет date да string да string да да string нет string да string да string да string нет string нет string да int да datetime да string да string да datetime да decimal да decimal да decimal да int да int да decimal да
5.19 Стоимость отмененных
TaxiIrregularReport_v1_row/ decimal да
(неисполненных) заказов, рублей. TaxiIrregularReport_v1_row_f17
В том числе оплата которых должна была осуществляться за безналичный расчет
5.20 Иные выплаты, перечисленные
TaxiIrregularReport_v1_row/ decimal да диспетчером автомобильному
TaxiIrregularReport_v1_row_f18 перевозчику, рублей
6 ИТОГО: количество исполненных TaxiIrregularReport_v1_total да заказов (по каждому УНП) за квартал
6.1 Сведения о количестве исполненных TaxiIrregularReport_v1_total/total_row да заказов**
7 ИТОГО: количество исполненных TaxiIrregularReport_v1_totalMonth1 нет заказов (по каждому УНП) за первый месяц квартала
7.1 Сведения о количестве исполненных TaxiIrregularReport_v1_totalMonth1/total_row да заказов**
8 ИТОГО: количество исполненных TaxiIrregularReport_v1_totalMonth2 нет заказов (по каждому УНП) за второй месяц квартала
8.1 Сведения о количестве исполненных TaxiIrregularReport_v1_totalMonth2/total_row да заказов**
9 ИТОГО: количество исполненных TaxiIrregularReport_v1_totalMonth3 нет заказов (по каждому УНП) за третий месяц квартала
9.1 Сведения о количестве исполненных TaxiIrregularReport_v1_totalMonth3/total_row да заказов**
10 Руководитель
TaxiIrregularReport_v1_chief string да
11 Главный бухгалтер
TaxiIrregularReport_v1_chiefaccountant string да
Таблица 2. Описание элемента total_row
Описание элемента
Элемент XML-документа
Тип Обязаданных тельный
УНП субъекта хозяйствования, получившего заказ TaxiIrregularReport_v1_row_f01 string да на перевозку пассажиров в нерегулярном сообщении
Сведения о заказчике. Количество перевезенных TaxiIrregularReport_v1_row_f08 int да пассажиров
Стоимость исполненных заказов, рублей. Всего, TaxiIrregularReport_v1_row_f11 decimal да в том числе:
Стоимость исполненных заказов, рублей. За
TaxiIrregularReport_v1_row_f12 decimal да наличный расчет
Стоимость исполненных заказов, рублей. За
TaxiIrregularReport_v1_row_f13 decimal да безналичный расчет
Отменено (не исполнено) заказов. Всего
TaxiIrregularReport_v1_row_f14 int да
Отменено (не исполнено) заказов, в том числе
TaxiIrregularReport_v1_row_f15 int да оплата которых должна была осуществляться за безналичный расчет
Стоимость отмененных (неисполненных) заказов, TaxiIrregularReport_v1_row_f16 decimal да рублей, всего
Стоимость отмененных (неисполненных) заказов, TaxiIrregularReport_v1_row_f17 decimal да рублей. В том числе оплата которых должна была осуществляться за безналичный расчет
Иные выплаты, перечисленные диспетчером
TaxiIrregularReport_v1_row_f18 decimal да автомобильному перевозчику, рублей
______________________________
* Содержит цифры и прописные буквы латинского алфавита. Указание специальных символов, а также пробелов не допускается.
** Описание элемента отражено в таблице 2.
УТВЕРЖДЕНО
СТРУКТУРА И ФОРМАТ информации о выполненных автомобильных перевозках пассажиров автомобилями-такси
Постановление Министерства по налогам и сборам Республики Беларусь 22.12.2023 № 38
Таблица 1
№ п/п
Описание элемента
Элемент XML-документа
1 Корневой элемент
TaxiCompanyReportXML
Атрибуты:
1.1 Версия документа version
1.2 Тип документа type
1.3 Код инспекции Министерства kodIMNS по налогам и сборам (далее - инспекция МНС)
1.4 Учетный номер плательщика UNP
(далее - УНП) (при наличии), представившего документ
1.5 Период, представляемых period сведений
1.6 Год, за который представляются year сведения
1.7 Тип периодичности term_type представления сведений
1.8 Признак внесения изменений isAdditions и (или) дополнений в представленные сведения
//Поля:
2 Дата представления сведений TaxiCompanyReport_v1_f000
3 Наименование инспекции МНС TaxiCompanyReport_v1_f002
4 Полное наименование
TaxiCompanyReport_v1_f003 юридического лица (фамилия, собственное имя, отчество (если таковое имеется) индивидуального предпринимателя
5 Информация о перевозках:
TaxiCompanyReport_v1_row
5.1 УНП (при наличии)
TaxiCompanyReport_v1_row/
TaxiCompanyReport_v1_row_f01
5.2 Наименование юридического TaxiCompanyReport_v1_row/ лица, фамилия, собственное TaxiCompanyReport_v1_row_f02 имя, отчество (если таковое имеется) индивидуального предпринимателя, получившего заказ на перевозку пассажиров автомобилем-такси
5.3 Фамилия, собственное имя, TaxiCompanyReport_v1_row/ отчество (если таковое имеется) carried_passengers водителя, осуществившего перевозку пассажиров автомобилем-такси
5.4 Государственный
TaxiCompanyReport_v1_row/ регистрационный знак
TaxiCompanyReport_v1_row_f04 автомобиля*
5.5 Марка (модель) автомобиля TaxiCompanyReport_v1_row/
TaxiCompanyReport_v1_row_f05
Тип Обязаданных тельный да int да string да string да string да int да int да int да boolean да date да string да string да да string да string да string нет string да string да
5.6 Начало работы на линии
TaxiCompanyReport_v1_row/
(начало смены) каждого
TaxiCompanyReport_v1_row_f06 автомобиля-такси
5.7 Исполнено заказов
TaxiCompanyReport_v1_row/ автомобилем-такси за смену, TaxiCompanyReport_v1_row_f07 всего (дата)
5.8 Исполнено заказов
TaxiCompanyReport_v1_row/ автомобилем-такси за смену, TaxiCompanyReport_v1_row_f08 всего (количество)
5.9 В том числе посредством
TaxiCompanyReport_v1_row/ электронной информационной TaxiCompanyReport_v1_row_f09 системы (далее - ЭИС), оплаченных с использованием реквизитов банковских платежных карточек
5.10 Наименование ЭИС
TaxiCompanyReport_v1_row/
TaxiCompanyReport_v1_row_f10
5.11 Окончание работы (окончание TaxiCompanyReport_v1_row/ смены) каждого автомобиля- TaxiCompanyReport_v1_row_f11 такси
5.12 Стоимость исполненных
TaxiCompanyReport_v1_row/ заказов;
rows_2023
Количество и стоимость отмененных заказов**
6 ИТОГО: количество
TaxiCompanyReport_v1_total исполненных заказов
(по каждому УНП) за квартал
6.1 УНП
TaxiCompanyReport_v1_total/unp
6.2 Сведения о количестве
TaxiCompanyReport_v1_total/ исполненных заказов:
quantity
6.2.1 Количество, всего
TaxiCompanyReport_v1_total/ quantity/х
6.2.2 В том числе посредством ЭИС, TaxiCompanyReport_v1_total/ оплаченных с использованием quantity/y реквизитов банковских платежных карточек
6.3 Стоимость исполненных
TaxiCompanyReport_v1_total/ заказов;
rows_2023
Количество и стоимость отмененных заказов**
7 ИТОГО: количество
TaxiCompanyReport_v1_totalMonth1 исполненных заказов
(по каждому УНП) за первый месяц квартала
7.1 УНП
TaxiCompanyReport_v1_totalMonth1 /unp
7.2 Сведения о количестве
TaxiCompanyReport_v1_totalMonth1/ quantity исполненных заказов:
7.2.1 Количество, всего
TaxiCompanyReport_v1_totalMonth1/ quantity/х
7.2.2 В том числе посредством ЭИС, TaxiCompanyReport_v1_totalMonth1/ оплаченных с использованием quantity/y реквизитов банковских платежных карточек
7.3 Стоимость исполненных
TaxiCompanyReport_v1_totalMonth1/ заказов;
rows_2023
Количество и стоимость отмененных заказов**
8 ИТОГО: количество
TaxiCompanyReport_v1_totalMonth2 исполненных заказов
(по каждому УНП) за второй месяц квартала
8.1 УНП
TaxiCompanyReport_v1_totalMonth2/ unp dateTime да date да int да int да string нет dateTime да да да string да да int да int да да нет string да да int да int да да нет string да
8.2 Сведения о количестве
TaxiCompanyReport_v1_totalMonth2/ да исполненных заказов:
quantity
8.2.1 Количество, всего
TaxiCompanyReport_v1_totalMonth2/ int да quantity/х
8.2.2 В том числе посредством ЭИС, TaxiCompanyReport_v1_totalMonth2/ int да оплаченных с использованием quantity/y реквизитов банковских платежных карточек
8.3 Стоимость исполненных
TaxiCompanyReport_v1_totalMonth2/ да заказов;
rows_2023
Количество и стоимость отмененных заказов**
9 ИТОГО: количество
TaxiCompanyReport_v1_totalMonth3 да исполненных заказов
(по каждому УНП) за третий месяц квартала
9.1 УНП
TaxiCompanyReport_v1_totalMonth3/unp string да
9.2 Сведения о количестве
TaxiCompanyReport_v1_totalMonth3/quantity исполненных заказов:
9.2.1 Количество, всего
TaxiCompanyReport_v1_totalMonth3/ int да quantity/х
9.2.2 В том числе посредством ЭИС, TaxiCompanyReport_v1_totalMonth3/ int да оплаченных с использованием quantity/y реквизитов банковских платежных карточек
9.3 Стоимость исполненных
TaxiCompanyReport_v1_totalMonth3/rows_2023 да заказов;
Количество и стоимость отмененных заказов**
10 ИТОГО: количество
TaxiCompanyReport_v1_totalES да исполненных заказов в разрезе каждой ЭИС (по каждому УНП) за квартал
10.1 УНП
TaxiCompanyReport_v1_totalES/unp string да
10.2 Количество исполненных
TaxiCompanyReport_v1_totalES /names_map int да заказов в разрезе каждой ЭИС
10.2.1 Наименование ЭИС
TaxiCompanyReport_v1_totalES/ string да names_map/nameES
10.2.2 Количество
TaxiCompanyReport_v1_totalES/ int да names_map/quantityES
10.2.3 Стоимость исполненных
TaxiCompanyReport_v1_totalES/ да заказов;
names_map/rows_2023
Количество и стоимость отмененных заказов**
11 ИТОГО: количество
TaxiCompanyReport_v1_totalESMonth1 нет исполненных заказов в разрезе каждой ЭИС (по каждому УНП) за первый месяц квартала
11.1 УНП
TaxiCompanyReport_v1_totalESMonth1/unp string да
11.2 Количество исполненных
TaxiCompanyReport_v1_totalESMonth1/names_map да заказов в разрезе каждой ЭИС
11.2.1 Наименование ЭИС
TaxiCompanyReport_v1_totalESMonth1/ string да names_map/nameES
11.2.2 Количество
TaxiCompanyReport_v1_totalESMonth1/ int да names_map/quantityES
11.2.3 Стоимость исполненных
TaxiCompanyReport_v1_totalESMonth1/ да заказов;
names_map/rows_2023
Количество и стоимость отмененных заказов**
12 ИТОГО: количество
TaxiCompanyReport_v1_totalESMonth2 нет исполненных заказов в разрезе каждой ЭИС (по каждому УНП) за второй месяц квартала
12.1 УНП
TaxiCompanyReport_v1_totalESMonth2/unp string да
12.2 Количество исполненных
TaxiCompanyReport_v1_totalESMonth2/names_map да заказов в разрезе каждой ЭИС
12.2.1 Наименование ЭИС
TaxiCompanyReport_v1_totalESMonth2/ string да names_map/nameES
12.2.2 Количество
TaxiCompanyReport_v1_totalESMonth2/ int да names_map/quantityES
12.2.3 Стоимость исполненных
TaxiCompanyReport_v1_totalESMonth2/ да заказов;
names_map/rows_2023
Количество и стоимость отмененных заказов**
13 ИТОГО: количество
TaxiCompanyReport_v1_totalESMonth3 нет исполненных заказов в разрезе каждой ЭИС (по каждому УНП) за третий месяц квартала
13.1 УНП
TaxiCompanyReport_v1_totalESMonth3/unp string да
13.2 Количество исполненных
TaxiCompanyReport_v1_totalESMonth3/names_map да заказов в разрезе каждой ЭИС
13.2.1 Наименование ЭИС
TaxiCompanyReport_v1_totalESMonth3/ string да names_map/nameES
13.2.2 Количество
TaxiCompanyReport_v1_totalESMonth3/ int да names_map/quantityES
13.2.3 Стоимость исполненных
TaxiCompanyReport_v1_totalESMonth3/ да заказов;
names_map/rows_2023
Количество и стоимость отмененных заказов**
14 ИТОГО: количество car_count_total да автомобилей-такси (по каждому
УНП) на конец квартала
14.1 УНП car_count_total/unp string да
14.2 Государственный car_count_total/count int да регистрационный знак автомобиля*
15 ИТОГО: оплачиваемый пробег paid_mileage_total да с пассажирами (по каждому
УНП) за квартал
15.1 УНП paid_mileage_total/unp string да
15.2 Оплачиваемый пробег paid_mileage_total/paid_mileage decimal да с пассажирами, километров
15.3 Иные выплаты, перечисленные paid_mileage_total/other_payments decimal да диспетчером автомобильному перевозчику, руб.
16 Руководитель
TaxiCompanyReport_v1_chief да
17 Главный бухгалтер
TaxiCompanyReport_v1_chiefaccountant да
Таблица 2. Описание элемента rows_2023
Описание элемента
Элемент XML-документа
Тип Обязаданных тельный
Стоимость исполненных заказов, рублей, всего, cost_of_completed_orders/total decimal да в том числе:
Стоимость исполненных заказов, рублей, cost_of_completed_orders/cash decimal да за наличный расчет
Стоимость исполненных заказов, рублей, cost_of_completed_orders/cashless decimal да за безналичный расчет
Стоимость исполненных заказов, рублей, всего cost_of_completed_orders/ decimal да за безналичный расчет, в том числе, заказанных bank_payment_cards посредством ЭИС и оплаченных с использованием реквизитов банковских платежных карточек
Количество и стоимость отмененных заказов, number_and_cost_of_canceled_orders/ int да количество, всего quantity
Количество и стоимость отмененных заказов, number_and_cost_of_canceled_orders/ decimal да стоимость всего, в том числе:
total
Оплата которых должна была осуществляться number_and_cost_of_canceled_orders/ decimal да за наличный расчет cash
Оплата которых должна была осуществляться number_and_cost_of_canceled_orders/ decimal да за безналичный расчет, всего cashless
В том числе, заказанных посредством ЭИС number_and_cost_of_canceled_orders/ decimal да и оплата которых должна была осуществляться bank_payment_cards с использованием реквизитов банковских платежных карточек
Оплачиваемый пробег с пассажирами, километров paid_mileage decimal да
Иные выплаты, перечисленные диспетчером other_payments decimal да автомобильному перевозчику, рублей
______________________________
* Содержит цифры и прописные буквы латинского алфавита. Указание специальных символов, а также пробелов не допускается.
** Описание элемента отражено в таблице 2.
УТВЕРЖДЕНО
Постановление Министерства по налогам и сборам Республики Беларусь 22.12.2023 № 38
СТРУКТУРА И ФОРМАТ информации о выполненных автомобильных перевозках пассажиров автомобилями-такси, заказанных с использованием электронной информационной системы, представляемой владельцем данной системы
Таблица 1
№ п/п
Описание элемента
Элемент XML-документа
1 Корневой элемент
TaxiESystemReportXML
Атрибуты:
1.1 Версия документа version
1.2 Тип документа type
1.3 Код инспекции Министерства kodIMNS по налогам и сборам (далее - инспекция МНС)
1.4 Учетный номер плательщика
UNP
(далее - УНП) (при наличии), представившего документ
1.5 Период представляемых сведений period
1.6 Год, за который представляются year сведения
1.7 Тип периодичности представления term_type сведений
1.8 Признак внесения изменений isAdditions и (или) дополнений в представленные сведения
//Поля:
2 Дата представления сведений
TaxiESystemReport_v1_f000
3 Наименование инспекции МНС TaxiESystemReport_v1_f002
4 Полное наименование владельца TaxiESystemReport_v1_f003 электронной информационной системы (далее - ЭИС)
5 Информация о перевозках:
TaxiESystemReport_v1_row
5.1 УНП (при наличии)
TaxiESystemReport_v1_row/
TaxiESystemReport_v1_row_f01
Тип Обязаданных тельный да int да string да string да string да int да int да int да boolean да date да string да string да да string да
5.2 Наименование юридического лица, TaxiESystemReport_v1_row/ string да фамилия, собственное имя,
TaxiESystemReport_v1_row_f02 отчество (если таковое имеется) индивидуального предпринимателя, получившего заказ на перевозку пассажиров автомобилем-такси
5.3 Государственный регистрационный TaxiESystemReport_v1_row/ string да знак автомобиля*
TaxiESystemReport_v1_row_f04
5.4 Марка (модель) автомобиля-такси TaxiESystemReport_v1_row/ string да
TaxiESystemReport_v1_row_f05
5.5 Дата (перевозки)
TaxiESystemReport_v1_row/ date да
TaxiESystemReport_v1_row_f08
5.6 Исполнено заказов автомобилем- TaxiESystemReport_v1_row/ int да такси, всего, количество
TaxiESystemReport_v1_row_f09
5.7 Стоимость исполненных заказов, TaxiESystemReport_v1_row/ decimal да рублей
TaxiESystemReport_v1_row_f12
5.8 Иные выплаты, перечисленные TaxiESystemReport_v1_row/ decimal да автомобильному перевозчику,
TaxiESystemReport_v1_row_f13 рублей
5.9 Фамилия, собственное имя,
TaxiESystemReport_v1_row/ string нет отчество (если таковое имеется) carried_passengers водителя, осуществившего перевозку пассажиров автомобилем-такси
5.10 Исполнено заказов автомобилем- TaxiESystemReport_v1_row/rows_2023 да такси; Стоимость исполненных заказов; Отменено (не исполнено) заказов автомобилем-такси;
Стоимость отменных
(неиспользованных) заказов**
6 ИТОГО: количество исполненных TaxiESystemReport_v1_total да заказов, стоимость исполненных заказов, иных выплат (по каждому
УНП) за квартал
6.1 УНП
TaxiESystemReport_v1_total/unp string да
6.2 Количество исполненных заказов, TaxiESystemReport_v1_total/triple да стоимость исполненных заказов, иных выплат
6.2.1 Исполнено заказов автомобилем- TaxiESystemReport_v1_total/triple/x int да такси, всего
6.2.2 Стоимость исполненных заказов TaxiESystemReport_v1_total/triple/y decimal да
6.2.3 Иные выплаты, перечисленные TaxiESystemReport_v1_total/triple/z decimal да автомобильному перевозчику, рублей
6.3 Исполнено заказов автомобилем- TaxiESystemReport_v1_total/rows_2023 да такси; Стоимость исполненных заказов; Отменено (не исполнено) заказов автомобилем-такси;
Стоимость отменных
(неиспользованных) заказов**
7 ИТОГО: количество исполненных TaxiESystemReport_v1_totalMonth1 нет заказов, стоимость исполненных заказов, иных выплат (по каждому
УНП) за первый месяц квартала
7.1 УНП
TaxiESystemReport_v1_totalMonth1/unp string да
7.2 Количество исполненных заказов, TaxiESystemReport_v1_totalMonth1/triple да стоимость исполненных заказов, иных выплат
7.2.1 Исполнено заказов автомобилем- TaxiESystemReport_v1_totalMonth1/triple/x int да такси, всего
7.2.2 Стоимость исполненных заказов TaxiESystemReport_v1_totalMonth1/triple/y decimal да
7.2.3 Иные выплаты, перечисленные TaxiESystemReport_v1_totalMonth1/triple/z decimal да автомобильному перевозчику, рублей
7.3 Исполнено заказов автомобилем- TaxiESystemReport_v1_totalMonth1/ да такси; Стоимость исполненных rows_2023 заказов; Отменено (не исполнено) заказов автомобилем-такси;
Стоимость отменных
(неиспользованных) заказов**
8 ИТОГО: количество исполненных TaxiESystemReport_v1_totalMonth2 нет заказов, стоимость исполненных заказов, иных выплат (по каждому
УНП) за второй месяц квартала
8.1 УНП
TaxiESystemReport_v1_totalMonth2/unp string да
8.2 Количество исполненных заказов, TaxiESystemReport_v1_totalMonth2/triple да стоимость исполненных заказов, иных выплат
8.2.1 Исполнено заказов автомобилем- TaxiESystemReport_v1_totalMonth2/triple/x int да такси, всего
8.2.2 Стоимость исполненных заказов TaxiESystemReport_v1_totalMonth2/triple/y decimal да
8.2.3 Иные выплаты, перечисленные TaxiESystemReport_v1_totalMonth2/triple/z decimal да автомобильному перевозчику, рублей
8.3 Исполнено заказов автомобилем- TaxiESystemReport_v1_totalMonth2/ да такси; Стоимость исполненных rows_2023 заказов; Отменено (не исполнено) заказов автомобилем-такси;
Стоимость отменных
(неиспользованных) заказов**
9 ИТОГО: количество исполненных TaxiESystemReport_v1_totalMonth3 нет заказов, стоимость исполненных заказов, иных выплат (по каждому
УНП) за третий месяц квартала
9.1 УНП
TaxiESystemReport_v1_totalMonth3/unp string да
9.2 Количество исполненных заказов, TaxiESystemReport_v1_totalMonth3/triple да стоимость исполненных заказов, иных выплат
9.2.1 Исполнено заказов автомобилем- TaxiESystemReport_v1_totalMonth3/triple/x int да такси, всего
9.2.2 Стоимость исполненных заказов TaxiESystemReport_v1_totalMonth3/triple/y decimal да
9.2.3 Иные выплаты, перечисленные TaxiESystemReport_v1_totalMonth3/triple/z decimal да автомобильному перевозчику, рублей
9.3 Исполнено заказов автомобилем- TaxiESystemReport_v1_totalMonth3/rows_2023 да такси; Стоимость исполненных заказов; Отменено (не исполнено) заказов автомобилем-такси;
Стоимость отменных
(неиспользованных) заказов**
10 ИТОГО: количество автомобилей- TaxiESystemReport_v1_totalCarsAmount да такси (по каждому УНП) на конец квартала
10.1 УНП
TaxiESystemReport_v1_totalCarsAmount/ string да unp
10.2 Количество автомобилей-такси TaxiESystemReport_v1_totalCarsAmount/ int да на конец квартала amount
11 Владелец ЭИС или
TaxiCompanyReport_v1_chief string да уполномоченный им представитель
12 Наименование ЭИС
TaxiESystemReport_v1_esystemname string да
Таблица 2. Описание элемента rows_2023
Описание элемента
Элемент XML-документа
Исполнено заказов автомобилем-такси, в том TaxiESystemReport_v1_row_2023_f01 числе оплаченных с использованием реквизитов банковских платежных карточек
Стоимость исполненных заказов, рублей, в том TaxiESystemReport_v1_row_2023_f02 числе оплаченных с использованием реквизитов банковских платежных карточек
Отменено (не исполнено) заказов автомобилем- TaxiESystemReport_v1_row_2023_f03 такси, всего
Отменено (не исполнено) заказов автомобилем- TaxiESystemReport_v1_row_2023_f04 такси, в том числе оплата которых должна была осуществляться с использованием реквизитов банковских платежных карточек
Стоимость отмененных (неисполненных)
TaxiESystemReport_v1_row_2023_f05 заказов, рублей, всего
Стоимость отмененных (неисполненных)
TaxiESystemReport_v1_row_2023_f06 заказов, рублей, в том числе оплата которых должна была осуществляться с использованием реквизитов банковских платежных карточек
Тип Обяза- данных тельный int да decimal да int да int да decimal да decimal да
______________________________ * Содержит цифры и прописные буквы латинского алфавита. Указание специальных символов, а также пробелов не допускается. ** Описание элемента отражено в таблице 2.
