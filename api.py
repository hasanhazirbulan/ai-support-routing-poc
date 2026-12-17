import os, sqlite3
from contextlib import closing
import psycopg
from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Literal
from routing import test,models,predict,compare

app=FastAPI()
dsn=os.getenv('DATABASE_URL')
@app.get('/samples')
def samples():
    return [m for m,_ in test]

@app.get('/benchmark')
def benchmark():
    return compare()

@app.get('/ticket/{index}')
def ticket(index:int):
    if not 0<=index<len(test):
        from fastapi import HTTPException
        raise HTTPException(404)
    msg,label=test[index]
    return dict(votes={n:predict(n,msg)[0] for n in models},expected=label)

class Decision(BaseModel):
    index:int=Field(ge=0,lt=len(test))
    queue:Literal['Delivery','Account','Returns','Billing']

@app.post('/review')
def review(d:Decision):
    with closing(psycopg.connect(dsn) if dsn else sqlite3.connect('reviews.sqlite')) as db:
        db.execute('CREATE TABLE IF NOT EXISTS reviews (sample INTEGER, queue TEXT, reviewed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)')
        args='%s,%s' if dsn else '?,?'
        db.execute(f'INSERT INTO reviews(sample,queue) VALUES ({args})',(d.index,d.queue))
        count=db.execute('SELECT count(*) FROM reviews').fetchone()[0]
        db.commit()
    return dict(count=count,storage='Postgres' if dsn else 'SQLite')
