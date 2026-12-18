# Alder Lane · AI Support Routing

**[Launch the live demo on Streamlit](https://alder-lane-support.streamlit.app/)** · No API keys required. Reviews stay in your browser session.

**Python · Streamlit · scikit-learn · FastAPI · PostgreSQL**

A customer writes “Waiting for refund after return.” All three classifiers send the ticket to Returns. At Alder Lane, Billing owns refunds. Can a routing assistant save agents time while still making mistakes like this easy to catch?

[Five-minute walkthrough](Walkthrough.mp4) · [Transcript](narration.txt) · [Customer brief](Brief.md) · [ROI report](ROI.md) · [Integration plan](Integration.md)

![Animated replay of a refund request. Three classifiers choose Returns and a reviewer corrects the queue to Billing.](docs/routing-replay.gif)

*Illustrated replay based on the [saved predictions](results.json). Alder Lane is fictional. All 48 messages are synthetic. The demo runs without API keys.*

## Project retrospective

**Problem.** Incorrect support routing causes avoidable transfers.

**Engineering decision & trade-off.** Compare inexpensive local classifiers; retain human final queue selection instead of fully automating decisions.

**What changed / evidence.** On 24 synthetic test tickets SVM got 22 correct, NB 21 and logistic regression 20. All misrouted the refund example. ROI is modeled, not realized.

**What I would do differently today.** Use a larger independent holdout, stratify errors by queue and measure actual correction time before setting an abstention threshold.


## Try the review workflow

| In the app | What to try | What to look for |
| --- | --- | --- |
| Review a ticket | Select “Tracking shows no movement” | All three models suggest Delivery. Save to reveal the reference queue. |
| Review a ticket | Select “Waiting for refund after return” | Change Returns to Billing and save. The review matches the reference. |
| Compare models | Expand Linear SVM errors | Inspect both mistakes, including a jacket exchange sent to Account. |
| Estimate ROI | Change net seconds saved from 40 to 10 | First-year value falls from $16,680 to a loss of $3,480. |

## What the models got right

Six examples per queue train each classifier. Six more per queue form the test set. The four queues are Delivery, Returns, Billing and Account.

| Local model | Correct | Accuracy | Median prediction | Provider fee |
| --- | ---: | ---: | ---: | ---: |
| Linear SVM | 22 / 24 | 91.7% | 0.2190 ms | $0 |
| Naive Bayes | 21 / 24 | 87.5% | 0.2104 ms | $0 |
| Logistic regression | 20 / 24 | 83.3% | 0.2176 ms | $0 |

One ticket separates the top two models. The sample is too small to choose a production winner. Timings exclude HTTP and storage, and will vary by machine. Hosting and review still cost money.

> **Evidence boundary**
> Only local classifiers were tested. GPT-5 mini and Claude Haiku 4.5 appear in a separate [hypothetical scenario](ROI.md#offline-scenario-with-hypothetical-api-results). Their accuracy, latency and token usage are assumptions. The optional paid runner is separate from the demo.

## When does the pilot pay off?

At 12,000 monthly tickets and 70% adoption, agents use 8,400 suggestions. At $24 per hour, one second saved per assisted ticket is worth $56 per month. The estimate allows $6,000 for setup and $350 per month for operations.

| Net seconds saved per use | Monthly hours recovered | Year-one net value | Projected ROI |
| ---: | ---: | ---: | ---: |
| 10 | 23.3 | −$3,480 | −34.1% |
| 20 | 46.7 | $3,240 | 31.8% |
| 40 | 93.3 | $16,680 | 163.5% |

**Break-even is 15.2 seconds per assisted ticket.** Measure handling time including corrections and repeat transfers before expanding. Recovered hours only translate into cash savings when spending falls.

## How the demo runs

```mermaid
flowchart LR
    A[Sample ticket] --> B[Streamlit]
    B --> C[Standalone mode]
    B --> D[Local FastAPI mode]
    C --> E[Three classifiers]
    D --> E
    E --> F[Agent review]
    F -->|Standalone| G[Session memory]
    F -->|Local API| H[(SQLite or Postgres)]
```

In standalone mode, a review stays in the visitor's session. The local development stack can persist decisions. Neither path sends replies or updates a real help desk. See the [integration plan](Integration.md) for proposed authentication, data handling and rollback controls.

## Local demo

Use Python 3.12. From this folder, create the environment once on a new machine.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

For the standalone experience, run `.venv/bin/python -m streamlit run app.py`. Test it with `.venv/bin/python check_cloud.py`.

Run `./run.sh` and open http://127.0.0.1:8501. FastAPI exposes http://127.0.0.1:8000/docs. Stop with Ctrl+C. Keep this unauthenticated demo local.

Choose “Tracking shows no movement” and then “Waiting for refund after return”. Compare suggestions, select a final queue and save to see the reference label. Each save appends a separate review. Inspect misclassifications in Compare models. Under Estimate ROI, reduce net seconds from 40 to 10.

For Postgres, set DATABASE_URL in the launcher environment to a dedicated development database with table creation rights. Without it, the service writes reviews.sqlite locally. No credentials belong in this repository.

## Reproduce

Run `.venv/bin/python check.py` for local API, ROI and mocked provider checks. Run `.venv/bin/python routing.py` for fresh local results. Source data, split and scoring are in routing.py. The saved results.json includes every miss.

## Optional hosted evaluation

Set OPENAI_API_KEY, OPENAI_MODEL, OPENAI_IN_PER_M, OPENAI_OUT_PER_M and CLAUDE_API_KEY, CLAUDE_MODEL, CLAUDE_IN_PER_M, CLAUDE_OUT_PER_M in the process environment. Supply USD per million input and output tokens. Choose text models compatible with Chat Completions and Messages respectively. Use standard uncached rates. Special discounts and service tiers are excluded.

```bash
.venv/bin/python routing.py --live > hosted.json
```

This makes 24 paid requests to each provider with synthetic messages, alongside the local SVM. No training examples are sent. This compares a supervised local model with zero-shot hosted prompts. Hosted timings include a fresh HTTP connection per request. Invalid labels count as errors. A transport or provider error stops the run. Retrying incurs additional charges.

## Private macOS setup for portfolio benchmarks

Use separate project keys with minimal permissions and spending alerts. Run these commands from the repository directory. The first opens masked system dialogs for missing keys. The second makes 48 paid requests and updates ROI.md and live-results.json only after a complete run.

```bash
.venv/bin/python credentials.py
.venv/bin/python live.py
```

Keychain items are AlderLane.OpenAI and AlderLane.Claude under account benchmark. To rotate, revoke the old key in the provider console, remove the corresponding item in Keychain Access and rerun setup. Use a trusted local Python installation. Never run unreviewed code with Keychain access. Never commit keys, screenshots of dashboards or raw responses. Inspect staged changes before pushing. The public Streamlit demo requires no provider secrets.
