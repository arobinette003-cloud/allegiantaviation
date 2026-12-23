"""python3 check.py slots                              -> open slots in the next 3 days, plus pending uploads
python3 check.py new <slug> "<question>" "<title>"  -> exit 1 if it repeats an earlier Short
python3 check.py log                                -> exit 1 if the log has a repeat or a double-booked slot"""
import csv,sys,re,os
from datetime import datetime,timedelta,time
from zoneinfo import ZoneInfo
NY=ZoneInfo('America/New_York');DAYS=3
rows=list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'log.csv'))))
STOP=set('a an the of to in on at is are do does did why what how when can could would your you plane planes airplane airplanes aircraft jet jets airliner fly flying flight flights happens happen if it its for and or with during mid now really shorts be there they have has'.split())
def words(s): return {re.sub(r'(ing|es|s)$','',w) for w in re.findall(r'[a-z0-9]+',s.lower()) if w not in STOP}
def clash(slug,q,t,others):
    out=[]
    for r in others:
        if r['slug']==slug: out.append((r['slug'],'same slug'));continue
        for a in(words(q),words(t)):
            for b in(words(r['question']),words(r['title'])):
                if a and b and len(a&b)/min(len(a),len(b))>=.6: out.append((r['slug'],'shared: '+', '.join(sorted(a&b))));break
            else: continue
            break
    return out
cmd=sys.argv[1]
if cmd=='slots':
    taken={datetime.fromisoformat(r['publish_at']) for r in rows};d=datetime.now(NY).date()
    for k in range(1,DAYS+1):
        for h in(15,19):
            s=datetime.combine(d+timedelta(k),time(h),NY)
            if s not in taken: print('OPEN',s.isoformat())
    for r in rows:
        if r['status']!='scheduled': print('PENDING',r['slug'],r['publish_at'])
elif cmd=='new':
    c=clash(*sys.argv[2:5],rows);print('REPEAT' if c else 'OK',c or '');sys.exit(bool(c))
else:
    bad=[(r['slug'],c) for i,r in enumerate(rows) if (c:=clash(r['slug'],r['question'],r['title'],rows[:i]))]
    p=[r['publish_at'] for r in rows];y=[r['youtube_id'] for r in rows if r['youtube_id']]
    if len(set(p))<len(p): bad.append('two Shorts in one slot')
    if len(set(y))<len(y): bad.append('same YouTube id twice')
    print(bad or 'OK',len(rows),'Shorts');sys.exit(bool(bad))
