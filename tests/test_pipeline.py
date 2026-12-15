import sqlite3
from run import run

def test_reconciliation(tmp_path):
    r=run(tmp_path,100); assert sum(x['contribution'] for x in r['annual'])==sum(x['contribution'] for x in r['monthly']) or abs(sum(x['contribution'] for x in r['annual'])-sum(x['contribution'] for x in r['monthly']))<1e-7
    assert all(x['failures']==0 for x in r['quality'])
def test_repeatability(tmp_path):
    assert run(tmp_path,50)==run(tmp_path,50)
def test_retention(tmp_path):
    r=run(tmp_path,100);assert all(0<x['retention']<=1 for x in r['cohort'])
def test_segment_reconciliation(tmp_path):
    r=run(tmp_path,100)
    for a in r['annual']:assert abs(a['contribution']-sum(s['contribution'] for s in r['segment'] if s['year']==a['year']))<1e-7
