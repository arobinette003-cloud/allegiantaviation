"""python3 slots.py slots        open posting slots for today and tomorrow (New York time)
python3 slots.py due          the one video to post now (slot from 15 min ahead to 2 h ago), or NONE
python3 slots.py set <slug> <status> [tiktok_id]
python3 slots.py log          every episode so far, to avoid repeats"""
import csv,sys,os
from datetime import datetime,timedelta,time
from zoneinfo import ZoneInfo
NY=ZoneInfo('America/New_York');HOURS=(13,17,20);P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'queue.csv')
rows=list(csv.DictReader(open(P)));now=datetime.now(NY);cmd=sys.argv[1]
if cmd=='slots':
    taken={datetime.fromisoformat(r['slot']) for r in rows if r['status']!='dropped'}
    for k in(0,1):
        for h in HOURS:
            s=datetime.combine(now.date()+timedelta(k),time(h),NY)
            if s>now+timedelta(minutes=20) and s not in taken: print('OPEN',s.isoformat())
elif cmd=='due':
    d=[r for r in rows if r['status']=='ready' and now-timedelta(hours=2)<=datetime.fromisoformat(r['slot'])<=now+timedelta(minutes=15)]
    print(d[-1] if d else 'NONE')
    for r in rows:
        if r['status']=='ready' and datetime.fromisoformat(r['slot'])<now-timedelta(hours=2): print('MISSED',r['slug'],r['slot'])
elif cmd=='set':
    for r in rows:
        if r['slug']==sys.argv[2]: r['status']=sys.argv[3];r['tiktok_id']=(sys.argv[4:] or [r['tiktok_id']])[0]
    w=csv.DictWriter(open(P,'w',newline=''),rows[0].keys());w.writeheader();w.writerows(rows)
else:
    for r in rows: print(r['slug'],'|',r['place'],'|',r['date'],'|',r['status'])
