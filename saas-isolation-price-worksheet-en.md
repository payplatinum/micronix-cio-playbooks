# SaaS isolation and pricing decision

| Decision field | What to record |
| --- | --- |
| Customer and service | Workload by customer class, burst pattern, and which term or service promise is under discussion. |
| Architecture | Resource boundaries at application and database layers, release owner, and recovery owner. |
| Acceptance evidence | Test window, p95 by class, verified recovery point, completed restore and impact on other customers. |
| Economics | Extra infrastructure per month, support hours and rate, setup, minimum term, required margin and surcharge. |
| Decision | Selected design, proposed price, acceptance owner and trigger for re-estimating the price. |

Example. Work with the enterprise customer in the dedicated app and database pools. Approve a pilot at a proposed surcharge of $1,050, or $1,290 including the base plan. Keep the thresholds of 120 ms for other customers and 140 ms for the enterprise customer. Sign the service terms after a test-environment run and a restore exercise. Reopen the price when measured support exceeds 5.5 hours per month.

<https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/general-design-principles.html>
