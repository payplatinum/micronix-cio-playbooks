# Пакет инвестиционного комитета / Investment committee kit

[Рабочая книга / Excel workbook](investment-committee.xlsx) · [Записка комитету](decision.ru.md) · [Decision memo](decision.en.md)

## Как использовать

В книге девять учебных инициатив на 13 недель. Все суммы указаны в тысячах долларов США. Расходы включают внешние платежи и дополнительные затраты квартала. Время штатных специалистов учитывается отдельно в человеко-неделях. Лимиты команд показывают ресурс, доступный после дежурств и текущих обязательств.

1. На листе **Комитет** задайте бюджеты, минимальный денежный резерв для каждого сценария и доступность трёх команд. Жёлтый фон обозначает редактируемые поля.
2. На листе **Портфель** замените учебные проекты, ответственных и оценки своими. Сохраните коды IT-01–IT-09. Для обязательного проекта укажите `1` в столбце E. Задайте этап от `1` до `9`. Для зависимости введите число из кода более раннего проекта, например `3` для IT-03. Пустое поле оставляет проект без этого предшественника.
3. В столбцах M–O поставьте `1`, чтобы включить проект в соответствующий сценарий, или `0`, чтобы отложить его. Сводка пересчитает три сценария сразу. Для просмотра списка решений выберите сценарий в `Комитет!C5`. Причины ошибок по строкам показаны в столбцах Q–U листа **Портфель**.
4. Сравните остаток сверх резерва, доступность команд и зависимости. Если сценарий проходит проверку, зафиксируйте решение и условия пересмотра в записке.

По умолчанию базовый сценарий включает пять проектов на **380 из 420 тыс. USD**. В расширенном сценарии после расходов остаётся ровно **15 тыс. USD** резерва. Архитектуре нужно **28 человеко-недель при лимите 24**. Для проверки введите `28` вместо `24` в `Комитет!C33` и посмотрите, как изменится статус расширенного сценария.

Суммы и загрузку можно вводить с точностью до двух знаков после запятой. Книга проверяет бюджет, наличие предшественников в сценарии и суммарную загрузку за квартал. Перед запуском разложите работы по неделям, чтобы проверить сроки передачи результатов и пики загрузки. У каждого проекта предусмотрено до двух прямых предшественников.

## How to use the workbook

The worked example covers nine fictional initiatives over 13 weeks. Cash figures are in USD thousands and include external payments and incremental project costs during the quarter. Existing payroll is represented through staff time in person-weeks. Team limits reflect availability after on-call and ongoing commitments.

1. In **Комитет** (Committee), set the three budget ceilings, minimum reserves, and team limits. Yellow cells are editable.
2. In **Портфель** (Portfolio), replace the sample project names, owners, and estimates. Keep codes IT-01 through IT-09 in place. Enter `1` in column E for mandatory work and give each project a phase from `1` to `9`. Enter a prerequisite as its numeric code, such as `3` for IT-03. A prerequisite must be in an earlier phase. Leave the field blank when it does not apply.
3. In columns M–O, enter `1` to include a project or `0` to defer it under **Минимум** (Minimum), **Базовый** (Base), or **Расширенный** (Expanded). All three totals update together. Use `Комитет!C5` to choose which project list to display. Columns Q–U on the Portfolio sheet show row-level input and prerequisite issues.
4. Review headroom above the reserve, team capacity, and prerequisites. Record the decision, owners, and review triggers in the memo.

The Base portfolio proposes five projects costing **USD 380k against a USD 420k ceiling**. Expanded leaves exactly **USD 15k** in reserve and requires **28 architecture person-weeks against 24 available**. To verify the capacity check, change `Комитет!C33` from `24` to `28` and check the Expanded status.

Cash and workload inputs accept up to two decimal places. The workbook checks quarterly totals and direct dependencies. Before scheduling delivery, put the work on a weekly plan to confirm handoffs and peak capacity. The template supports up to two direct prerequisites per initiative.

Method and context are described in [How I turned business priorities into IT strategy](https://micronix.info/en/projects/cio-board-level-it-strategy/). Attribution and reuse terms are in the [repository license](../LICENSE.md).
