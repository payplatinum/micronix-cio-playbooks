# AI pilot acceptance

Use this kit to prepare a decision on whether to scale a pilot, extend the test, or stop and resolve a critical issue. It combines completed tasks, reviewer acceptance, critical errors and operating cost in one decision record.

## Run the worked example

Use Python 3.10 or later. Run the command from this folder.

```sh
python3 evaluate.py review-example.csv thresholds.json
```

The [synthetic example](review-example.csv) has 12 tasks. The model completed 11, and reviewers accepted 10 without material rework. Total cost was EUR 41.21, or EUR 4.12 per accepted task. The result is **extend the pilot** because business acceptance is 83.33% against the example target of 90%. [Expected output](example-results.json) · [Decision brief](decision.en.md)

## Use it for your pilot

1. Agree on representative scenarios, the sample size and the thresholds with process owners before the run. Set what counts as completion, acceptance without material rework and a critical error.
2. Fill in [review-template.csv](review-template.csv) with one row per attempted task. Include technical failures, review time and model usage for rejected tasks. Keep underlying evidence in an approved workspace and use anonymised task IDs here.
3. Use one currency for each run. Include model usage and retries in `model_cost`, all reviewer time in `review_minutes`, and the pilot share of infrastructure in `allocated_infrastructure_cost`. Include other material costs in the decision brief if they sit outside these fields.
4. Run `python3 evaluate.py review.csv thresholds.json`. Use the checks and the evidence to record the decision owner, action and next review in the [one-page brief](decision.en.md).

| Field | What to record |
| --- | --- |
| `task_id`, `scenario` | Unique task ID and representative work scenario |
| `completed` | Whether the system returned the required output in time |
| `accepted` | Whether the process owner could use the output without material correction |
| `critical_error` | Whether a failure met the critical severity agreed before the run |
| `model_cost`, `review_minutes` | Actual cost of model activity and reviewer effort for the task |
| `review_note` | Reason for the rating or reference to evidence |

Use `yes` or `no` for the three flags. Both rates use all attempted tasks. Cost per accepted task includes **all** model, review and allocated infrastructure costs. The report shows a blank value as JSON `null` when zero answers were accepted. Rounding applies to displayed values after the decisions are calculated.

The script prioritises **stop and remediate** when the critical error limit is exceeded. It returns **scale** when all checks pass and **extend the pilot** when there are remaining gaps. Process owners and the decision maker review the result and set the rollout scope. The 12-task example illustrates the calculation. Set thresholds and sample size for your own workload before a real evaluation.

## На русском

Возьмите [таблицу для проверяющих](review-template.csv) и зафиксируйте критерии в [настройках](thresholds.json) до начала прогона. Укажите все задания, включая сбои, и учтите расходы на ответы, которые пришлось отклонить. В учебном примере технически завершились 11 задач из 12, но приняли только 10. Из-за этого решение — продлить пилот. [Одностраничная записка для руководства](decision.ru.md)

[How the method relates to an enterprise AI pilot](https://micronix.info/en/projects/governed-corporate-ai-platform/)
