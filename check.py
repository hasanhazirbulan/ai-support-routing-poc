import tempfile,os
from unittest.mock import patch
from fastapi.testclient import TestClient
import api
from routing import roi, predict, test, train
assert not set(m for m,_ in test)&set(m for m,_ in train)
assert len(test)==24
assert roi()['year_one']==16680 and roi(seconds=10)['year_one']==-3480
assert roi(adoption=0)['payback'] is None
with tempfile.TemporaryDirectory() as folder:
    os.chdir(folder)
    api.dsn=None
    with TestClient(api.app) as c:
        assert len(c.get('/samples').json())==24
        assert c.get('/ticket/-1').status_code==404
        assert len(c.get('/ticket/0').json()['votes'])==3
        assert len(c.get('/benchmark').json())==3
        assert c.post('/review',json=dict(index=1,queue='Other')).status_code==422
        assert c.post('/review',json=dict(index=1,queue='Billing')).json()['count']==1
for name in ('OPENAI','CLAUDE'):
    env={name+'_'+k:v for k,v in dict(API_KEY='mock',MODEL='mock',IN_PER_M='1',OUT_PER_M='2').items()}
    with patch.dict(os.environ,env),patch('routing.httpx.post') as post:
        post.return_value.raise_for_status.return_value.json.return_value=dict(
            usage=dict(input_tokens=10,output_tokens=2,prompt_tokens=10,completion_tokens=2),
            content=[dict(text='Billing')],choices=[dict(message=dict(content='Billing'))])
        assert predict(name,'refund')==('Billing',14e-6)
print('Checks passed')
