"""What happens when something breaks: outages, bad pages, an empty purse, failed corrections. No Claude calls."""
exec(open(__file__.replace('breakage_offline','wire_offline'),encoding='utf-8').read().split('# publish + boss overrides urgent')[0])
import anthropic, yaml, anthropic._exceptions as _x
httpx=getattr(_x,'httpx2',None) or _x.httpx  # the library renamed it
import wire_summary as ws
REQ=httpx.Request('POST','https://api.test'); err=lambda code,body='x':anthropic.APIStatusError(body,response=httpx.Response(code,request=REQ),body=None)
DOWN=anthropic.APIConnectionError(request=REQ)
new=lambda:{"seen":{"z":"x"},"pending":[],"spend":{}}
what=lambda st:[e['what'] for e in st['log']]
# whose fault was it?
for e,ours in ((DOWN,1),(err(529),1),(err(500),1),(err(429),1),(err(401),1),(err(200,'overloaded_error'),1),(httpx.ReadError('cut'),1),(err(400,'Your credit balance is too low'),1),(wire.OutOfMoney('x'),1),
               (err(400,'bad schema'),0),(ValueError('reply was cut off'),0),(KeyError('x'),0)): assert wire.our_side(e)==bool(ours),e
# an outage halfway through a story, five passes long: it costs the story nothing, and it runs when the service is back
for role in ('reporter','checker','boss'):
    st=new(); script={**base(),role:DOWN}; assert not wire.run(None,st,now,[art(1)])
    for n in range(1,6): assert not wire.run(None,st,step(n),[])
    assert st['pending'][0]['tries']==0 and 'dropped' not in what(st) and what(st).count('outage')==6,(role,what(st))
    script=base(); w=wire.run(None,st,step(6),[]); assert len(w)==1 and not st['pending']; w[0].unlink()
# a story that can't be confirmed still gets two tries, and a big one is reported
st=new(); script={**base(),'desk':{'stories':[pick([1],imp=5)]},'checker':ValueError('cut off')}; wire.run(None,st,now,[art(1)]); assert st['pending'][0]['tries']==1; wire.run(None,st,step(1),[])
assert not st['pending'] and 'dropped' in what(st) and 'dropped_big' in what(st)
# the desk itself is down: the news is seen again next time
st=new(); script={**base(),'desk':err(529)}; wire.run(None,st,now,[art(1)]); assert 'a1' not in st['seen'] and what(st)==['outage']; script=base(); w=wire.run(None,st,step(1),[art(1)]); assert len(w)==1; w[0].unlink()
# a page that breaks the reader costs one story, not the pass
_g=wire.gather
def bad_gather(s,*a,**k):
    if s['articles'][0]['id']=='a1': raise RecursionError('odd page')
    return _g(s,*a,**k)
wire.gather=bad_gather; st=new(); script={**base(),'desk':{'stories':[pick([1]),pick([2])]}}; w=wire.run(None,st,now,[art(1),dict(art(2),title='Other news entirely')]); assert len(w)==1 and len(st['pending'])==1; w[0].unlink(); wire.gather=_g
# odd characters never reach a file, a page or a request
ODD='\x00\x0b\x7f\x85\ud800\ufeff'; st=new(); prompts.clear(); script={**base(),'reporter':{**good,'headline':good['headline']+ODD},'checker':{**ok,'headline':good['headline']+ODD,'brief':good['brief']+ODD}}
w=wire.run(None,st,now,[dict(art(1),title='Story'+ODD,summary='s'*50+ODD)]); assert len(w)==1 and not wire._ODD.search(w[0].read_text(encoding='utf-8').replace('\n','')) and not wire.check_file(w[0])
assert all(not wire._ODD.search(p) for _,p in prompts); w[0].unlink()
# an approved brief that can't be saved leaves no file behind and waits
_c=wire.check_file; wire.check_file=lambda p:['broken']; st=new(); script=base(); assert not wire.run(None,st,now,[art(1)]) and not list(wire.WIRE_DIR.glob('*')) and len(st['pending'])==1; wire.check_file=_c
(wire.WIRE_DIR/'2026-12-17-0000-broken.md').write_text('---\ntitle: "a\n---\n'); assert wire.published()==[]; next(wire.WIRE_DIR.glob('*')).unlink()
# a date written a way we didn't expect
for said,got in (('First Published: 2026 Sept 8','2026-09-08'),('First Published: 2026 December 3','2026-12-03'),('First Published: 2026 Smarch 3','')):
    wire._dates.clear(); _h=wire._html; wire._html=lambda u,s=said:s; assert wire.page_date('https://z.test/p')==got,(said,wire.page_date('https://z.test/p')); wire._html=_h
_f,_k=wire.fetch_feed,wire.kev_articles; wire.fetch_feed=lambda f:[art(1),dict(art(2),published_at=None),dict(art(3),published_at='2026-12-18T01:00:00')] if f is wire.FEEDS[0] else []; wire.kev_articles=lambda n:1/0
assert [a['id'] for a in wire.fetch_all(now)]==['a1']; wire.fetch_feed,wire.kev_articles=_f,_k
# the $8 is a wall: no call starts past it, from anyone, and nothing is lost
st=new(); st['spend']['2026-12-18']=wire.MAX_DOLLARS_PER_DAY-0.01; calls.clear(); script=base(); assert not wire.run(None,st,now,[art(1)]) and not calls and 'a1' not in st['seen'] and st['money_out'] and 'outage' not in what(st)
T9=wire.Team(None,st,now)
for role in ('review','recheck','desk','auditor'):
    try: T9.ask(role,'p',wire.BOSS_SCHEMA,'low'); assert 0,role
    except wire.OutOfMoney: pass
st=new(); st['spend']['2026-12-18']=wire.MAX_DOLLARS_PER_DAY-.3; wire.choose=lambda t,q,*a:([s.update(full=True) or s for s in q],[]); w=wire.run(None,st,now,[art(1)]); assert st['spend']['2026-12-18']<=wire.MAX_DOLLARS_PER_DAY+.05,st['spend']; [x.unlink() for x in w]
if not w: script=base(); w=wire.run(None,st,now+timedelta(days=1),[]); assert len(w)==1; w[0].unlink()
wire.choose=all_full
# many at once can't slip past it together
from concurrent.futures import ThreadPoolExecutor
st=new(); st['spend']['2026-12-18']=wire.MAX_DOLLARS_PER_DAY-.2; T9=wire.Team(None,st,now); _gen=wire.generate
def slow(*a,**k): import time; time.sleep(.2); return _gen(*a,**k)
wire.generate=slow; script=base()
def buy(_):
    try: T9.ask('checker','p',wire.CHECK_SCHEMA if hasattr(wire,'CHECK_SCHEMA') else wire.BOSS_SCHEMA,'low'); return 1
    except wire.OutOfMoney: return 0
    except AssertionError: return 1
with ThreadPoolExecutor(12) as ex: got=sum(ex.map(buy,range(12)))
assert got<=2 and abs(T9.flying)<1e-9,(got,T9.flying); wire.generate=_gen
# the review: two paid tries a day, then it stops and says so; an outage before it starts isn't a try
R9=datetime(2026,12,19,14,tzinfo=timezone.utc); tries=[]; _rv=wire.review
def rv(team,n):
    tries.append(1)
    if PAID[0]: team.state['spend'][team.day]=round(team.spent+.3,2)
    raise ERR[0]
wire.review=rv; st=new(); wire.Team(None,st,R9).log('x','y')
PAID,ERR=[False],[DOWN]
for n in range(4): wire.boss_rounds(wire.Team(None,st,R9+timedelta(minutes=30*n)),[],[],R9+timedelta(minutes=30*n))
assert len(tries)==4 and st['review_tries']==['2026-12-19',0]
PAID[0]=True; tries.clear()
for n in range(6): wire.boss_rounds(wire.Team(None,st,R9+timedelta(minutes=30*n)),[],[],R9+timedelta(minutes=30*n))
assert len(tries)==2 and what(st).count('review_stuck')==1
t2=R9+timedelta(days=1); wire.boss_rounds(wire.Team(None,st,t2),[],[],t2); assert len(tries)==3; wire.review=_rv
# a correction that can't run is tried again with the reason, then reported; an outage isn't a try
_rc=wire.recheck; told=[]; OUT=[[]]
def rc(team,b,pool,n,last=True,why=''):
    told.append((last,why)); x=OUT[0].pop(0)
    if isinstance(x,Exception): raise x
    return x
wire.recheck=rc; wire.review=lambda *a:None; B=lambda i:dict(id=i,title='Title '+i,date=R9-timedelta(hours=30)); st=new(); rounds=lambda:wire.boss_rounds(wire.Team(None,st,R9),[B('b1')],[],R9)
OUT[0]=[DOWN,'too long',None]; rounds(); assert not st['rechecked'] and not st['recheck_tries']; rounds(); assert not st['rechecked']; rounds(); assert st['rechecked']==['b1'] and told==[(False,''),(False,''),(True,'too long')] and 'recheck_stuck' not in what(st) and not st['recheck_tries'],told
st=new(); OUT[0]=['a','b']; rounds(); rounds(); rounds(); assert what(st)==['recheck_stuck'] and st['log'][0]['brief']=='b1' and st['rechecked']==['b1']; wire.recheck,wire.review=_rc,_rv
# the real recheck, with a correction that breaks a rule: no error is counted until the last try
st=new(); script=base(); w=wire.run(None,st,now,[art(1)]); b=wire.published()[0]; d2=now+timedelta(hours=30); EV='Acme fixed CVE-2026-12345 in 4.5.6 after 1,200 hosts.'
wrong=dict(**good,verdict='wrong',severity='material',what_was_wrong='Said 4.5.5.',evidence=EV,correction_note=''); script={'recheck':wrong}; t=wire.Team(None,st,d2)
stuck=wire.recheck(t,b,[],d2,last=False); assert stuck and 'recheck_material_error' not in what(st),stuck
prompts.clear(); stuck=wire.recheck(t,b,[],d2,True,stuck); assert 'could not run, because: ' in prompts[0][1] and stuck.startswith('an error was found') and what(st).count('recheck_material_error')==1 and not wire.published()[0].get('corrected'); w[0].unlink()
# orders need evidence, however the boss came to give them
O=lambda o,v:dict(order=o,value=v,why='w',measure='dollars_per_brief',target=.5,days=2); days=lambda n,k=2:{f'2026-12-{10+i}':{'published_first_time':n} for i in range(k)}
give=lambda scores,d,**k:(lambda s:([x['order'] for x in wire.give_orders(wire.Team(None,s,now),[d])],s))(dict(scores=scores,spend={},**k))
assert give(days(3),O('research','none'))[0]==[] and give(days(4),O('research','none'))[0]==['research']
posts=lambda n:{str(i):dict(at='2026-12-10',ids={},X_numbers=dict(views=1)) for i in range(n)}
assert give(days(9),O('social_posts','none'),posted=posts(19))[0]==[] and give(days(9),O('social_posts','none'),posted=posts(20))[0]==['social_posts']
open_=[dict(order='research',value='every story',day='2026-12-10',status='open')]
held,s=give(days(4),O('research','none'),decisions=[dict(open_[0])]); assert not held and 'order_held' in what(s)
bad=days(4); bad['2026-12-11']['recheck_minor_error']=1; assert give(bad,O('research','none'),decisions=[dict(open_[0])])[0]==['research']
# the record survives a run that is cut off mid-save, and posts survive a lost record
st=new(); st['posted']={'p1':dict(at=now.isoformat(),ids={'X':{'id':'1'}},tries={'X':1},X_numbers={})}; wire.POSTED_FILE=T/'posted.json'; wire.save_state(st,now); wire.back_up_posts(st); assert not list(T.glob('*.new'))
wire.STATE.write_text('{"seen": {'); s=wire.load_state(); assert s['posted']['p1']['ids']=={'X':{'id':'1'}} and s['seen']=={}; wire.STATE.unlink(); assert wire.load_state()['posted']
# the email says what broke, and says nothing on a normal day
wire.PLATFORM_FILE=T/'none.json'; st=new(); t=wire.Team(None,st,now); mail=lambda s:ws.summary(s,[],now+timedelta(hours=1))[1]
assert 'WHAT BROKE' not in mail(st)
t.log('outage','a','x'); t.log('outage','b','x'); t.log('review_stuck','The daily review','ValueError'); t.log('recheck_stuck','Old story','too long',brief='q'); t.log('correction_unsent','Quest','X',brief='q'); t.log('dropped_big','Big one')
st['money_out']=now.isoformat(); st['posted']={'p':dict(at=now.isoformat(),ids={},tries={'X':3})}; m=mail(st)
for x in ('failed in 1 run.','$8 ran out at 19:00','review failed twice','Old story. too long','"Quest" could not be posted on X','X refused 1 post after'): assert x in m.split('STORIES:')[0],(x,m)
assert 'Big one' in m.split('BIG NEWS WE MISSED')[1].split('SITE AND')[0]; print(m.split('STORIES:')[0])
c=dict(id='q',title='New headline',date=now-timedelta(hours=30),corrected='December 18: x'); t.log('recheck_material_error','Old headline','w',brief='q'); ws.one=lambda *a:{'url':'u'}; assert 'New headline: December 18: x' in ws.summary(st,[c],now+timedelta(hours=1))[1]
# the X link trial: held until it ends, then the boss must rule; the email shows the count
lk=lambda d:dict(d,order='x_links'); held,s9=give(days(9),lk(O('x','4 a day')),posted=posts(30)); assert not held and any('trial' in e['detail'] for e in s9['log'])
assert 'still running' in wire.link_trial({},now) and 'IT HAS ENDED' in wire.link_trial({'x_followers':{'a':7}},datetime(2027,1,17,15,tzinfo=timezone.utc))
import zoneinfo; pp=lambda h,v,l:dict(at=datetime(2026,12,21,h,tzinfo=wire.HOME).isoformat(),ids={},X_numbers=dict(views=v),**({'x_link':'2026-12-21 day'} if l else {}))
assert '4 (of 3 posts) with a link, 2 (of 1 posts) without' in wire.link_trial({'posted':dict(a=pp(9,3,1),b=pp(10,4,1),c=pp(11,9,1),d=pp(12,2,0),e=pp(20,99,0))},now)
st=new(); st['x_followers']={'d':6}; assert '6 followers, goal 15' in mail(st)
# the post line is checked like the rest and reaches the page
st=new(); P='Attackers have hit 1,200 hosts since Monday, and no logins were needed.'; script={**base(),'checker':{**ok,'post_line':P}}; w=wire.run(None,st,now,[art(1)]); assert len(w)==1 and wire.published()[0]['post_line']==P and st['ranks'][w[0].stem]; w[0].unlink()
assert wire.problems({**ok,'post_line':'It hit 98,765 hosts.'},'x')[0]
# CISA's busy day is one story however the count grows, and its recheck has facts to read
_kev=wire.kev_catalog; many=lambda n:{f'CVE-2026-{9000+i}':dict(cveID=f'CVE-2026-{9000+i}',vendorProject=f'V{i}',product='P',shortDescription='Bad.',dateAdded='2026-12-18',dueDate='2026-12-21',knownRansomwareCampaignUse='Unknown') for i in range(n)}
ids=[]
for n in (5,7): wire.kev_catalog=lambda n=n:many(n); ids.append([a['id'] for a in wire.kev_articles(now)])
assert ids==[['kev-batch-2026-12-18']]*2,ids; wire.kev_catalog=_kev
# a date a few hours ahead waits its turn instead of being lost
st=new(); a=dict(art(1),published_at=step(6).isoformat()); assert not wire.scout(st,[],now,[a]) and 'a1' not in st['seen'] and wire.scout(st,[],step(6),[a])
# a source that stays silent is named in the email after a day
wire.fetch_feed=lambda f:[] if f is wire.FEEDS[1] else [art(1)]; wire.kev_articles=lambda n:[]; st=new(); wire.fetch_all(now); wire.note_silence(st,now); q=wire.FEEDS[1]['name']; assert list(st['silent'])==[q] and 'Nothing from' not in mail(st)
wire.note_silence(st,step(50)); assert st['silent'][q]==now.isoformat(); assert f'Nothing from {q} for 2 days' in ws.summary(st,[],now+timedelta(hours=49))[1]; wire._silent[:]=[]; wire.note_silence(st,now); assert not st['silent']; wire.fetch_feed,wire.kev_articles=_f,_k
# a bare site name counts the way X counts it
from x_thread import x_len
assert x_len('Use x.ai now')==12-4+23 and x_len('Version 4.5.6 of e.g. this. Next')==32 and x_len('ASP.\u2060NET')<12 and x_len('Booking.com')==23
# a page's correction time survives being written and read again
p=wire.WIRE_DIR/'2026-12-18-0000-t.md'; wire.WIRE_DIR.mkdir(exist_ok=True); wire.write_brief(p,dict(title='T',date=now,summary='s',last_modified_at=now)); b=wire.published()[0]; assert b['last_modified_at'].replace(tzinfo=None)==now.replace(tzinfo=None); wire.write_brief(p,{k:v for k,v in b.items() if k!='id'}); assert p.read_text().count(f'last_modified_at: {now:%Y-%m-%d %H:%M:%S} +00:00')==1; p.unlink()
print('BREAKAGE OK')
