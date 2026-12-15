import sqlite3, random, csv, json, argparse
from pathlib import Path
ROOT=Path(__file__).parent

def run(out='outputs',n=2000,seed=42):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    db=sqlite3.connect(out/'bank.sqlite');db.executescript('DROP TABLE IF EXISTS performance; DROP TABLE IF EXISTS customers; CREATE TABLE customers(id INTEGER PRIMARY KEY, segment TEXT NOT NULL, region TEXT NOT NULL, product TEXT NOT NULL); CREATE TABLE performance(id INTEGER REFERENCES customers(id), month INTEGER CHECK(month BETWEEN 1 AND 24), revenue INTEGER, cost INTEGER, loss INTEGER, exited INTEGER CHECK(exited IN (0,1)), PRIMARY KEY(id,month));')
    r=random.Random(seed); customers=[]; facts=[]
    for i in range(1,n+1):
        s=r.choices(['Mass','Premium','Young'],[.6,.2,.2])[0]; region=r.choice(['South','North','Midlands','London']); product=r.choice(['Current account','Personal loan','Credit card']);customers.append((i,s,region,product))
        for m in range(1,25):
            y=int(m>12); rev=round(r.uniform(2500,6500)*({'Mass':1,'Premium':2,'Young':.65}[s])*(1+.07*y));cost=round(r.uniform(1200,2600)*(1+.19*y));loss=round(r.uniform(100,500)*(1+.35*y)*(2 if product!='Current account' else .1));exit=int(r.random()<(.003+.004*y)*(1.5 if s=='Young' else 1));facts.append((i,m,rev,cost,loss,exit))
            if exit:break
    db.executemany('INSERT INTO customers VALUES(?,?,?,?)',customers);db.executemany('INSERT INTO performance VALUES(?,?,?,?,?,?)',facts);db.commit()
    result={}
    for name in ['annual','segment','monthly','cohort','quality']:
        cur=db.execute((ROOT/'sql'/f'{name}.sql').read_text());cols=[x[0] for x in cur.description];rows=cur.fetchall();result[name]=[dict(zip(cols,row)) for row in rows]
        with (out/f'{name}.csv').open('w',newline='') as f:w=csv.writer(f);w.writerow(cols);w.writerows(rows)
    assert all(x['failures']==0 for x in result['quality']);(out/'metrics.json').write_text(json.dumps(result,indent=2));db.close();return result
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',default='outputs');p.add_argument('--customers',type=int,default=2000);a=p.parse_args();run(a.output,a.customers)
