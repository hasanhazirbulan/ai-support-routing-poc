# Alder Lane | Investment decision

**Fund a measurement pilot only.** At 70% adoption, the project needs 15.2 seconds of net time saved per assisted ticket to cover year-one costs. The proposed 40 seconds is an assumption. A routing accuracy score cannot establish time savings.

## Year-one economics in USD

The example assumes 12,000 tickets monthly, 70% adoption, $24 per loaded labor hour, $6,000 setup and $350 monthly operations. Setup allows 100 hours at $60. Operations allows $150 for hosting and inference plus five hours of support at $40. Replace these planning allowances with quotes and measured usage.

| Net seconds saved | Hours recovered monthly | Monthly value after operations | Year-one net | ROI |
|---:|---:|---:|---:|---:|
| 10 | 23.3 | $210 | −$3,480 | −34.1% |
| 20 | 46.7 | $770 | $3,240 | 31.8% |
| 40 | 93.3 | $1,890 | $16,680 | 163.5% |

At 40 seconds, 8,400 uses × 40 ÷ 3,600 yield 93⅓ hours monthly. Annual capacity is worth $26,880. Subtract $10,200 in year-one costs and divide the remainder by those costs for ROI. Setup payback is $6,000 ÷ $1,890, about 3.2 months from full adoption. The model assumes immediate steady volume and ignores ramp-up.

Capacity converts to cash only when payroll, overtime or hiring costs actually fall. If half of recovered capacity has economic value, the base case produces the same value as the 20-second row. With no productive reuse or spending reduction, the full $10,200 is a cost.

## Pilot gates

Collect at least 1,000 representative tickets in shadow mode. Have reviewers label them independently and adjudicate disagreements. Require at least 90% overall accuracy and 85% recall in each queue before offering suggestions. These are proposed gates for customer sign-off. Check representativeness and extend the trial for sparse queues.

Randomize eligible tickets between assisted and manual handling. Count all review and correction time, including dismissed suggestions. Compare average active seconds per eligible ticket across groups. At 12,000 monthly tickets the break-even threshold is 10.625 seconds per eligible ticket, equivalent to 15.18 per assisted ticket at 70% adoption. Require the lower 95% confidence bound to clear that threshold, no increase in repeat transfers and no privacy incidents. Recalculate if operating costs change.

## Local benchmark

| Model | Correct | Accuracy | Median ms | API fees / 1,000 |
|---|---:|---:|---:|---:|
| Naive Bayes | 21/24 | 87.5% | 0.2104 | $0 |
| Logistic | 20/24 | 83.3% | 0.2176 | $0 |
| Linear SVM | 22/24 | 91.7% | 0.2190 | $0 |

Each model trained on 24 examples and scored the same 24 unseen messages. Timing is the median across messages of the mean of 30 warm predictions per message. This excludes training, API transport and storage. Local prediction incurs no external inference fees. Compute is part of the operations allowance.

Linear SVM led by just one ticket over Naive Bayes. All three sent “Waiting for refund after return” to Returns, while the reference queue was Billing. Keep reviewer override enabled even on unanimous votes. The sample is too small to rank models reliably or clear the pilot gates. See [all errors](results.json). This local run excludes hosted APIs. See the offline scenario below.

## Offline scenario with hypothetical API results

**Only the Linear SVM was measured in this three-way comparison.** Neither provider was called. The two hosted rows illustrate a one-ticket improvement under different latency assumptions. These values are arbitrary planning inputs, with no evidence that either service would achieve them.

| Model | Evidence | Correct | Accuracy | Median ms | API $/1k | API $/month | Year-one net $ | ROI |
|---|---|---|---|---|---|---|---|---|
| Linear SVM | Measured locally | 22/24 | 91.7% | 0.219 | 0.000 | 0.00 | 16,680.00 | 163.53% |
| GPT-5 mini | Hypothetical | 23/24 | 95.8% | 850 | 0.045 | 0.54 | 16,673.52 | 163.36% |
| Claude Haiku 4.5 | Hypothetical | 23/24 | 95.8% | 650 | 0.150 | 1.80 | 16,658.40 | 162.97% |

Reproduce with `.venv/bin/python scenario.py`. The SVM timing covers local prediction only. Hosted times represent assumed end-to-end latency. The projected ROI column uses assumptions for every row, including the SVM.

Assume 100 input and 10 total billable output tokens per request, including any reasoning tokens. The example uses USD per million tokens of $0.25 input and $2 output for [GPT-5 mini](https://developers.openai.com/api/docs/models/gpt-5-mini) and $1 input and $5 output for [Claude Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview). Actual token usage, retries and invoices are unknown.

All 12,000 monthly tickets incur inference before an agent decides whether to accept a suggestion. For this comparison, the full $350 monthly budget covers non-API operations and token fees are added separately. Hold adoption at 70% and net time saved at 40 seconds to isolate cost. No assumed accuracy gain is converted into labor savings.

**Decision:** Pilot the local SVM first. At this volume, one extra second saved per assisted ticket is worth $56 per month. That exceeds either illustrative API bill. Measure review time, transfers and accuracy on representative tickets before paying for a hosted option.
