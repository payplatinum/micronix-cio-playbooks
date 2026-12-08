# Investment committee decision on the IT portfolio

Worked example for a 13-week quarter. The figures come from the [workbook](investment-committee.xlsx).

## Decision

Approve the Base portfolio with a **USD 420k ceiling** and authorize **USD 380k** in commitments. Leave **USD 40k** uncommitted, including the **USD 15k** minimum reserve. Assign the CIO to confirm owners, acceptance dates, and the weekly delivery plan.

| Scenario | Projects | Ceiling / spend, USD k | Headroom above reserve, USD k | Architecture, person-weeks | Decision |
| --- | ---: | ---: | ---: | ---: | --- |
| Minimum | 3 | 300 / 255 | 30 | 13 of 24 | Keep as the fallback. Reporting migration and monitoring move to a later quarter. |
| Base | 5 | 420 / 380 | 25 | 20 of 24 | Approve. Engineering and data use 31 of 48 person-weeks. Operations and security use 29 of 36. |
| Expanded | 7 | 520 / 505 | 0 | 28 of 24 | Revisit after securing additional architecture capacity. |

## Fund now

| Project | Spend, USD k | Sample acceptance criterion |
| --- | ---: | --- |
| IT-01 Access and MFA | 55 | All administrative accounts use MFA. The team has tested emergency access. |
| IT-02 Service recovery | 105 | A drill restores two critical services within four hours and limits data loss to one hour. |
| IT-03 Integration platform | 95 | Two agreed sources use the shared integration layer. The team has tested error handling and retries. |
| IT-04 Reporting migration | 75 | After IT-03 acceptance, the reporting owner reconciles three critical reports within 0.1% on control totals. |
| IT-05 Monitoring and on-call | 50 | After the IT-02 drill, the team verifies that critical alerts reach on-call staff and trigger the recovery procedure. |

## Defer and set review criteria

| Project | Conditions for reconsideration |
| --- | --- |
| IT-06 Data quality controls | Confirm IT-03 acceptance in week six. At the same estimates, adding IT-06 requires a ceiling of **USD 455k**, including the reserve, and **23 architecture person-weeks**. |
| IT-07 Support AI pilot | Confirm IT-05 and IT-06 acceptance. The expanded portfolio needs the **USD 520k ceiling** and **four additional architecture person-weeks**. Before launch, agree the cost target per support case, the evaluation set, and the stopping criterion. |
| IT-08 Team self-service | Revisit if the business can move reporting migration and measurements show a queue for routine requests. Replacing IT-04 with IT-08 brings spend from **USD 380k to USD 350k** at current estimates. |
| IT-09 Warehouse automation | Measure current handling time and error rates. Return with a payback estimate, a logistics owner, and an agreed delivery window. |

In week six, the CIO reviews forecast spend, team availability, and prerequisite acceptance. Bring the review forward if projected unspent cash falls below USD 15k, any team exceeds its limit, or a late prerequisite threatens its dependent project's delivery window.

## Record for the next committee meeting

| Field | Entry |
| --- | --- |
| Date and decision owner | |
| Selected scenario, funding ceiling, and reserve | |
| Approved initiatives and acceptance criteria | |
| Deferred initiatives and review criteria | |
| Review date and owners | |
