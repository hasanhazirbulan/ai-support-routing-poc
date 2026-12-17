"""Run only with synthetic data. Persist aggregate metrics only."""
import os, json, datetime
from pathlib import Path
import httpx
from routing import compare

config = dict(OPENAI_MODEL='gpt-5-mini', OPENAI_IN_PER_M='0.25', OPENAI_OUT_PER_M='2',
              CLAUDE_MODEL='claude-haiku-4-5-20251001', CLAUDE_IN_PER_M='1', CLAUDE_OUT_PER_M='5')
root = Path(__file__).resolve().parent

def update(rows, report):
    marker = '## Live comparison'
    prior = report.read_text().split(marker)[0].rstrip()
    out = [prior, '', marker, '', f'Run on {datetime.date.today()} with 24 synthetic test cases. Each hosted model received one request per case. Local timings exclude transport. Hosted timings include a new HTTPS connection per message.', '',
           '| Model | Correct | Accuracy | Median ms | API $ / 1k | Monthly API $ | Year-one net | ROI |',
           '|---|---:|---:|---:|---:|---:|---:|---:|']
    for row in rows:
        monthly = row['api_usd_per_1000']*12
        cost = 10200 + monthly*12
        net = 26880-cost
        out.append(f"| {row['model']} | {row['correct']}/24 | {row['accuracy']}% | {row['median_ms']:.2f} | {row['api_usd_per_1000']:.5f} | {monthly:.2f} | ${net:,.2f} | {100*net/cost:.2f}% |")
    out += ['', 'For this sensitivity analysis, all 12,000 tickets are classified before adoption. The $350 monthly allowance is held fixed for non-API operations. Token charges are incremental. Time saved and adoption are assumed equal across models. Measure correction time before deciding.',
            '', 'Costs use reported token counts at standard USD input/output rates per million tokens for [GPT-5 mini](https://developers.openai.com/api/docs/models/gpt-5-mini) ($0.25/$2) and [Claude Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) ($1/$5). Invoice discounts, taxes and retries are excluded.']
    tmp = report.with_suffix('.tmp')
    tmp.write_text('\n'.join(out)+'\n')
    tmp.replace(report)

if __name__=='__main__':
    from credentials import credentials
    os.environ.update(config)
    os.environ.update(credentials())
    try:
        rows = compare(True)
    except httpx.HTTPStatusError as e:
        raise SystemExit(f'{e.request.url.host} returned HTTP {e.response.status_code}. Report unchanged.') from None
    except Exception:
        raise SystemExit('Benchmark failed. Check connectivity and provider access. Report unchanged.') from None
    safe = [{k:r[k] for k in ('model','correct','accuracy','median_ms','api_usd_per_1000')} for r in rows]
    update(safe,root/'ROI.md')
    (root/'live-results.json').write_text(json.dumps(safe,indent=2)+'\n')
    print('Updated ROI.md and live-results.json')
