# Alder Lane · Support routing

**Portfolio disclosure** — The [offline scenario](ROI.md#offline-scenario-with-hypothetical-api-results) compares a measured local SVM with hypothetical GPT-5 mini and Claude Haiku 4.5 outcomes. No API keys or credits are required. The demo shows this scenario under Compare models. All financial outcomes are projections.

Start with [the brief](Brief.md), [ROI and benchmark](ROI.md), [integration plan](Integration.md) or [five-minute walkthrough](Walkthrough.mp4). A [transcript](narration.txt) is included.

## Local demo

Use Python 3.12. From this folder, create the environment once on a new machine.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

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
