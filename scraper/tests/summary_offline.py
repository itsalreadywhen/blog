"""The morning email and the review's timing, offline."""
import sys; sys.path.insert(0,'scraper')
import wire, wire_summary as ws
from datetime import datetime, timezone, timedelta
from pathlib import Path
U=lambda *a:datetime(*a,tzinfo=timezone.utc); due=lambda t,r='':wire.review_due({'reviewed':r},t)
# 6am Mountain is 13:00 UTC in winter, 12:00 in summer; never in the evening, when the UTC day turns over
assert not due(U(2026,12,20,12,59)) and due(U(2026,12,20,13,0)) and not due(U(2026,12,20,14,0),'2026-12-20') and not due(U(2026,12,21,1,0),'2026-12-20')
assert not due(U(2026,7,20,11,59)) and due(U(2026,7,20,12,0))
# every morning the review is due no later than the email
for d in range(365):
    for h in range(24):
        t=U(2026,12,20,h,30)+timedelta(days=d)
        if 7<=t.astimezone(ws.HOME).hour<17: assert due(t),t
wire.NOTES=Path('../wtest_notes.json'); now=U(2026,12,20,14,10); at=U(2026,12,20,13,10).isoformat()
N=lambda t:dict(note=t,why='w',since='2026-12-20',by='x',repeats=0)
ev=lambda what,who,d:dict(at=at,what=what,title=who,detail=d)
wire.save_notes({'reporter':[N('Name the version first.')],'desk':[N('Group the news.')]})
st=dict(summary_sent=U(2026,12,19,14,12).isoformat(),spend={'2026-12-20':2.0},
 log=[ev('learned','desk','Group the news. Because: I split it.'),ev('repeated','reporter','Name the version first. Because: I forgot.'),ev('learned','checker','A struck rule. Because: gone.')],
 decisions=[dict(order='checker_effort',value='high',why='Old.',status='cancelled by the publisher',day='2026-12-20',due='2026-12-25'),dict(order='daily_huddle',value='none',why='Costly.',status='open',day='2026-12-20',due='2026-12-24')],
 reviews=[dict(at=at,summary='Good night.',own_mistakes='None found.',ask_publisher='',audit=dict(for_publisher='The limit may be more than needed.'))])
_,b=ws.summary(st,[],now); assert 'Group the news.' in b and '(sharpened an earlier rule): Name the version' in b and 'struck rule' not in b
assert 'cancelled' not in b and 'daily huddle: none, until 2026-12-24' in b and 'more than needed' not in b and 'review at 06:10 Mountain' in b
b1={'id':'x','title':'T','date':now-timedelta(hours=1),'beat':'attack'}; ws.one=lambda *a:{'url':'https://x.test'}
need=lambda q:ws.summary({**st,'reviews':[{**st['reviews'][0],'ask_publisher':q}]},[b1],now)[1].split('STORIES:')[0]
assert 'Nothing today.' in need('') and 'Nothing today.' in need('Spending was low.') and 'May I have Slack?' in need('May I have Slack?')
assert 'something is stuck' in b.split('STORIES:')[0] and 'No review since' in ws.summary({**st,'reviews':[]},[b1],now)[1]
T=wire.Team(None,{'spend':{},'scores':{},'pending':[1,2]},now); assert 'to 14:10 UTC' in wire.books_note(T) and '2 stories are waiting' in wire.books_note(T)
import json; wire.PLATFORM_FILE=Path('../wtest_platform.json')
assert 'did not run' in b
wire.PLATFORM_FILE.write_text(json.dumps(dict(checked=at,problems=[],findings=[]))); assert 'Everything matches.' in ws.summary(st,[],now)[1]
wire.PLATFORM_FILE.write_text(json.dumps(dict(checked=at,problems=[f'problem {n}' for n in range(7)],findings=[])))
pb=ws.summary({**st,'reviews':[{**st['reviews'][0],'platform':'Readers are not affected.'}]},[],now)[1]; assert 'problem 4' in pb and 'problem 5' not in pb and 'and 2 more' in pb and 'not affected' in pb
wire.PLATFORM_FILE.unlink(); wire.NOTES.unlink(); print('SUMMARY OK')
