"""Offline planning assumptions, never written to live-results.json."""
import json
from pathlib import Path
from routing import roi

def comparison():
    saved = json.loads(Path(__file__).with_name('results.json').read_text())
    svm = next(r for r in saved if r['model']=='Linear SVM')
    cases = [
        ('Linear SVM','Measured locally',svm['correct'],svm['median_ms'],0,0),
        ('GPT-5 mini','Hypothetical',23,850,0.25,2),
        ('Claude Haiku 4.5','Hypothetical',23,650,1,5),
    ]
    rows=[]
    for name,status,hits,ms,price_in,price_out in cases:
        per_k=(100*price_in+10*price_out)/1000
        monthly=12*per_k
        returns=roi(monthly=350+monthly)
        rows.append({'Model':name,'Evidence':status,'Correct':f'{hits}/24',
                     'Accuracy':f'{hits/24:.1%}','Median ms':str(ms),
                     'API $/1k':f'{per_k:.3f}','API $/month':f'{monthly:.2f}',
                     'Year-one net $':f"{returns['year_one']:,.2f}",
                     'ROI':f"{returns['roi_pct']:.2f}%"})
    return rows

if __name__=='__main__':
    rows=comparison()
    print('| '+' | '.join(rows[0])+' |')
    print('|'+ '---|'*len(rows[0]))
    for row in rows:
        print('| '+' | '.join(row.values())+' |')
