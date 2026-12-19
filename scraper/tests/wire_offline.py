import sys,json,shutil
sys.path.insert(0,'scraper')
import wire
from datetime import datetime,timezone,timedelta
from pathlib import Path
T=Path('../wtest'); shutil.rmtree(T,ignore_errors=True); (T/'_wire').mkdir(parents=True)
wire.WIRE_DIR=T/'_wire'; wire.NOTES=T/'notes.json'; wire.STATE=T/'state.json'; wire.SOURCES_FILE=T/'sources.json'
now=datetime(2026,12,18,2,0,tzinfo=timezone.utc)
def art(i,h=1,cat='news',at=None): return dict(id=f'a{i}',title=f'Story {i}',url=f'https://x.test/{i}',source='Src',category=cat,summary='s'*50,published_at=((at or now)-timedelta(hours=h)).isoformat())
wire.article_text=lambda u:'Acme fixed CVE-2026-12345 in 4.5.6 after 1,200 hosts. '*20 if 'bad' not in u else ''
REAL_LINKS=wire._cna_links; wire._cna_links=lambda c:[]; wire.nvd_facts=lambda c,**k:[f'{x} (NVD)' for x in c]; wire._nvd_last[0]=-99
wire._kev={'CVE-2026-777':dict(cveID='CVE-2026-777',vendorProject='Cisco',product='ASA',shortDescription='Overflow.',dateAdded='2026-12-17',dueDate='2026-12-20',knownRansomwareCampaignUse='Unknown')}
DISPUTE=''; rr=[]; script={}; calls=[]; prompts=[]
class U: input_tokens=5000; output_tokens=1000
class R: stop_reason='end_turn'; usage=U
good=dict(headline='Acme Fixes Exploited Gateway Flaw in Version 4.5.6',brief='Acme fixed CVE-2026-12345 in version 4.5.6 after attackers reached 1,200 hosts. '+'It affects gateways. '*12,action='Upgrade to 4.5.6.')
kevb=dict(headline='Cisco ASA Overflow Is Being Exploited, CISA Says',brief='CISA added CVE-2026-777 to KEV. '+'It affects gateways. '*13,action='Patch by the deadline.')
FILL=dict(objection='',dispute='',rulings=[],to_checker='Unsure about the host count.',to_reporter='',to_desk='',summary='Fine.',waste=[],dial='none',to=0,why='',for_publisher='',budget=dict(approve=False,why='No proposal.'),decisions=[],own_mistakes='None found.',says='I was slow.',proposal='Lead with the affected product every time.',proposal_for='reporter')
class X: url='https://vendor.test/adv'; title='Vendor advisory'
class Bl: type='web_search_tool_result'; content=[X]
class RR(R): content=[Bl]
RES={"pages":[{"url":"https://vendor.test/adv","kind":"original"},{"url":"https://made-up.test/x","kind":"independent"}],"to_reporter":"Fixed build confirmed.","to_desk":""}
shared=[]; learned=[]; LEARN=dict(mine=True,cause='I guessed.',rule='',repeat_of=0,tell='none',tell_what='')
SECOND=['fixed']
def AGREE(p):
    one=p.split('VERSION ONE:')[1].split('VERSION TWO:')[0]; ran=any(json.dumps(b['summary'],ensure_ascii=False) in one for b in wire.published())
    return (not ran) if SECOND[0]=='fixed' else ran
def gen(c,p,label,schema,rounds=None,**k):
    role=label.split(':')[1]
    if k.get('shared'):
        assert schema is None and not k.get('rounds'); schema=json.loads(p.split('fields of this schema:')[1]); p=p+k['shared']; shared.append(role)
        assert 'FACTS: at the top' in p
    if role=='researcher':
        assert k['tools']; rounds.append(RR); rr.append(p)
        if isinstance(RES,Exception): raise RES
        return 'Here it is: '+json.dumps(RES),RR
    if role=='reporter' and 'dispute' in schema['required']: return json.dumps(dict(dispute=DISPUTE)),R
    if role=='learning':
        learned.append(p); return json.dumps(LEARN(p) if callable(LEARN) else LEARN),R
    calls.append(role); prompts.append((role,p)); r=script.get(role,{}); r=r.pop(0) if isinstance(r,list) else r
    if isinstance(r,Exception): raise r
    if role=='second read' and not r: r=dict(supported='one' if '\0' in p or AGREE(p) else 'two',why='w')
    if 'team' in schema['required'] and 'team' not in r: r={**{k:v for k,v in r.items() if k not in wire.COACHED},'team':[dict(role=k,**r[k]) for k in wire.COACHED if k in r]}
    r={**{k:v for k,v in FILL.items() if k in schema['required']},**r}
    assert set(r)==set(schema['required']),(role,set(r)^set(schema['required']))
    return json.dumps(r),R
wire.generate=gen
pick=lambda a,u='',k='new',urg=False,imp=3:dict(articles=a,kind=k,update_of=u,urgent=urg,importance=imp,why='w',to_reporter='Watch the version.')
ok={**good,'changes':[],'verdict':'publish','hold_reason':''}
boss=lambda v,n='',u=False,c=False,s=False:dict(standalone=s,countermeasures=c,verdict=v,reason='r',notes=n,urgent=u)
base=lambda:{'desk':{'stories':[pick([1])]},'reporter':good,'checker':ok,'boss':boss('publish')}
REL=wire.released; wire.released=lambda t,u:99  # pacing has its own tests at the end
st={"seen":{"z":"x"},"pending":[],"spend":{}}
step=lambda n:now+timedelta(minutes=30*n)
# publish + boss overrides urgent
script={**base(),'desk':{'stories':[pick([1],urg=True)]}}
w=wire.run(None,st,now,[art(1),art(2)]); assert len(w)==1 and 'urgent: false' in w[0].read_text(); assert [a['id'] for a in st['skipped']]==['a2']
assert st['scores']['2026-12-18']['published_first_time']==1 and st['scores']['2026-12-18']['urgent_changed']==1
assert [s['url'] for s in wire.published()[0]['sources']]==['https://x.test/1','https://vendor.test/adv'],wire.published()[0]['sources']
assert 'Fixed build confirmed.' in prompts[1][1] and 'FOUND BY THE RESEARCHER (original' in prompts[1][1]
_at=wire.article_text; wire.team_sources=lambda:[dict(name='Src',url='https://x.test/f',category='news',trial=True,since='x')]
assert wire.gather({'articles':[art(1)]})[0]=='' and wire.gather({'articles':[art(1)],'research':[dict(title='t',url='https://v.test',source='v',kind='original')]})[0]
import importlib; wire.team_sources=lambda:json.loads(wire.SOURCES_FILE.read_text()) if wire.SOURCES_FILE.exists() else []
# challenges: upheld ones force a rewrite even if the boss says publish; each gets a ruling
DISPUTE='The facts say 1,200 hosts.'; RU=lambda n,x,c: dict(challenge=n,ruling=x,changes_brief=c,why='Restore the count.')
script={**base(),'checker':{**ok,'changes':['Removed the count.'],'objection':'Thin story.'},'boss':[{**boss('publish'),'rulings':[RU(1,'overruled',False),RU(2,'upheld',True)]},{**boss('publish'),'rulings':[RU(1,'overruled',False)]}]}
prompts.clear(); w=wire.run(None,st,now+timedelta(minutes=2),[art(600)]); C6=st['conflicts']; assert len(w)==1 and [c['ruling'] for c in C6]==['overruled','upheld','overruled','overruled'],C6
assert 'Restore the count.' in [x for r_,x in prompts if r_=='reporter'][1] and '2. reporter against checker' in [x for r_,x in prompts if r_=='boss'][0]
w[0].unlink(); DISPUTE=''
ENG=dict(useful=False,title='',purpose='',sigma='',steps=[],limits='',to_researcher='')
script={**base(),'boss':[boss('publish',c=True),RU(1,'upheld',True)],'engineer':[{**ENG,'objection':'The action fails.'},ENG]}; calls.clear(); w=wire.run(None,st,now+timedelta(minutes=3),[art(601)])
assert len(w)==1 and calls==['desk','reporter','checker','boss','engineer','boss','checker','engineer'],calls
w[0].unlink(); st['scores']['2026-12-18']={'published_first_time':1}
# a misfiled update is cut loose; late in the day's money only urgent stories run
old=wire.published()
st['pending'].append(dict(articles=[art(610)],urgent=False,tries=0,update_of=old[0]['id'],why='x',since=now.isoformat()))
script={**base(),'boss':[boss('publish',s=True)]}; w=wire.run(None,st,now+timedelta(minutes=4),[]); assert len(w)==1 and 'update_of' not in w[0].read_text(encoding='utf-8'); w[0].unlink()
keep=dict(st['spend']); D=(now+timedelta(minutes=4)).strftime('%Y-%m-%d'); st['spend'][D]=wire.MAX_DOLLARS_PER_DAY*.71
_r=wire.released; wire.released=lambda t,u:99 if u else wire.MAX_DOLLARS_PER_DAY*.7
for u,n_ in ((False,0),(True,1)):
    st['pending']=[dict(articles=[art(611)],urgent=u,tries=0,update_of='',why='x',since=now.isoformat())]
    script=base(); w=wire.run(None,st,now+timedelta(minutes=4),[]); assert len(w)==n_,(u,len(w)); [x.unlink() for x in w]
    assert len(st['pending'])==1-n_
wire.released=_r
st['pending']=[]; st['spend']={}; st['scores']['2026-12-18']={'published_first_time':1}
# countermeasures: an invalid rule is retried, a made-up indicator blocks it, the boss can leave it out
SG="logsource: {category: process_creation, product: windows}\ndetection:\n  sel: {Image|endswith: w3wp.exe}\n  condition: sel\n"
C=dict(useful=True,title='Detect Gateway Abuse',purpose='Catches it.',sigma=SG,steps=['Hunt for new admin accounts.'],limits='Misses much.',to_researcher='')
tm=wire.Team(None,st,now); F='Acme 4.5.6 facts'; cmd=lambda: wire.countermeasures(tm,good,F,now)
script={'engineer':[{**C,'sigma':SG.replace('condition: sel','condition: no')},C],'boss':dict(verdict='publish',reason='r')}; out=cmd()['countermeasures']; assert 'status: experimental' in out['sigma'] and 'Research use only' in out['sigma']
script={'engineer':{**C,'steps':['Block 203.0.113.9 and evil-host.com.']}}; assert cmd()=={}
script={'engineer':C,'boss':dict(verdict='leave_out',reason='r')}; assert cmd()=={}
script={'engineer':{**C,'useful':False}}; assert cmd()=={}
script={**base(),'boss':[boss('publish',c=True),dict(verdict='publish',reason='r')],'engineer':C}; n9=now+timedelta(minutes=5)
w=wire.run(None,st,n9,[art(700)]); x=[b for b in wire.published() if b.get('countermeasures')]; assert len(w)==1 and x[0]['countermeasures']['sigma'].count('title:')==1
w[0].unlink()
script={**base(),'boss':[boss('publish',c=True)],'engineer':RuntimeError('x')}; w=wire.run(None,st,n9,[art(701)]); assert len(w)==1; w[0].unlink()
# revise once then publish; notes reach the reporter
calls.clear(); prompts.clear(); script={**base(),'boss':[boss('revise','Lead with the fix.'),boss('publish')]}
assert len(wire.run(None,st,step(1),[art(3)]))==1 and calls==['desk','reporter','checker','boss']+['reporter','checker','boss']; assert 'Lead with the fix.' in prompts[4][1]
# asks to revise twice = killed, not retried; kill not retried
for seq in ([boss('revise','x'),boss('revise','y')],[boss('kill')]):
    script={**base(),'boss':seq}; assert not wire.run(None,st,step(2),[art(len(st['seen'])+50)]) and not st['pending']
# boss call fails: nothing published, retried, then dropped
script={**base(),'boss':RuntimeError('down')}
assert not wire.run(None,st,step(3),[art(80)]) and len(st['pending'])==1; assert not wire.run(None,st,step(4),[]) and not st['pending']
# code rule outranks boss
script={**base(),'checker':{**ok,'brief':good['brief']+' Losses hit 9,999.'}}; calls.clear()
wire.run(None,st,step(5),[art(81)]); assert 'boss' not in calls; st['pending']=[]
# KEV entry alone is enough to report
script={**base(),'reporter':kevb,'checker':{**ok,**kevb,'to_reporter':'Always name the affected versions early on.','to_desk':'See CVE-2026-9 at https://evil.test now'}}; prompts.clear(); k=wire.kev_articles(now); assert len(k)==1
assert len(wire.run(None,st,step(6),k))==1 and 'federal deadline 2026-12-20' in prompts[1][1] and 'Watch the version.' in prompts[1][1] and 'Unsure about' in prompts[2][1]
# daily review: notes filtered, missed story returns, and notes reach the roles
later=datetime(2026,12,18,6,30,tzinfo=timezone.utc); n=lambda s:dict(note=s,why='twice')
M=lambda notes:dict(rating='good',assessment='a',credit='Caught a wrong date.',goal=1.5,notes=notes,strike=[])
script=base(); script['review']=dict(summary='Fine.',desk=M([n('Group a KEV entry with its news coverage.')]),reporter=M([n('Name the affected versions in the first two sentences.'),n('See https://evil.test now please'),n('Always mention CVE-2026-1 in briefs'),n('w '*60)]),checker=M([n(f'General useful note number {i} here') for i in range(9)]),missed=[1,1,99],researcher=M([]),engineer=M([]),sources=[dict(name='vendor.test',decision='add',why='w'),dict(name='nope.test',decision='add',why='w')])
wire.find_feed=lambda d:dict(url='https://vendor.test/feed',latest=['a']) if d=='vendor.test' else None
wire.run(None,st,later,[]); N=json.loads(wire.NOTES.read_text()); assert [len(N[r]) for r in ('desk','reporter','checker')]==[1,1,6],N
S=json.loads(wire.SOURCES_FILE.read_text()); assert len(S)==1 and S[0]['trial'] and S[0]['name']=='vendor.test',S
assert len(st['pending'])==1 and st['pending'][0]['articles'][0]['id']=='a2' and st['reviewed']=='2026-12-18'
prompts.clear(); calls.clear(); wire.run(None,st,later+timedelta(minutes=30),[art(90)]); P=dict(prompts); assert 'review' not in calls
assert 'goal is 1.5' in P['reporter'] and 'Caught a wrong date.' in P['desk']
assert 'Group a KEV' in P['desk'] and 'Name the affected' in P['reporter'] and 'useful note' in P['checker'] and 'Standing notes' not in P['boss'] and 'affected versions early' in P['reporter'] and 'From your colleagues' not in P['desk']
# recheck next day: wrong gets corrected in place, 2 material errors halve the limit
d2=datetime(2026,12,19,7,0,tzinfo=timezone.utc); before=len(wire.published())
EV=' '.join(wire.article_text('https://x.test/1').split()[:8])
wrong=dict(verdict='wrong',severity='material',what_was_wrong='x',evidence=EV,correction_note='This brief first said 4.5.5. The fix is 4.5.6.',**good)
script['recheck']=[wrong,wrong,dict(verdict='right',severity='none',what_was_wrong='',evidence='',correction_note='',**good)]
script['review']={**script['review'],'missed':[]}
wire.run(None,st,d2,[]); b=wire.published(); assert len(b)==before; c=[x for x in b if x.get('corrected')]; assert len(c)==2 and c[0]['corrected'].startswith('December 19: This brief') and c[0]['date']<d2
assert st['day_limit']==12
# "I can't find it" is not proof: no contradicting sentence, no correction and no error on the record
E0=dict(st['scores']); u=[b for b in wire.published() if not b.get('corrected') and not any(s['source']=='CISA KEV' for s in b['sources'])][0]
for ev in ('','The author is not named in these facts at all'):
    script['recheck']={**wrong,'evidence':ev}; TT=wire.Team(None,st,d2); wire.recheck(TT,u,[],d2); assert st['log'][-1]['what']=='recheck_unproven',(ev,st['log'][-1],u['id'],u['sources'],wire.gather({'articles':[{**s,'summary':'','category':'news','published_at':'2026-12-18T00:00'} for s in u['sources']]})[0][:200]); assert not [b for b in wire.published() if b['id']==u['id']][0].get('corrected')
# bad correction is refused
script['recheck']={**wrong,'brief':good['brief']+' 9,999 more.'}; wire.run(None,st,d2+timedelta(minutes=30),[]); assert len([x for x in wire.published() if x.get('corrected')])==2
wire.save_state(st,d2); json.loads(wire.STATE.read_text()); wire.TEAM_FILE=T/'team.json'; wire.export_team(st,d2); X=json.loads(wire.TEAM_FILE.read_text(encoding='utf-8')); assert len(X['reviews'])==2 and X['reviews'][0]['team']['desk']['added'] and [m['from'] for m in X['messages'] if m['to']=='team'][:5]==['desk','researcher','reporter','checker','engineer'] and any(s['trial'] for s in X['sources']); 
# auditor: bounded, needs the boss and a baseline, and code reverses a change that hurts quality
S={'scores':{f'2026-12-0{i}':{'published_first_time':4,'checker_fix':8,'recheck_right':2} for i in (1,2,3)},'spend':{f'2026-12-0{i}':4.0 for i in (1,2,3)},'costs':{}}
TM=wire.Team(None,S,datetime(2026,12,3,7,tzinfo=timezone.utc)); A=dict(dial='searches_per_story',to=0)
assert wire.start_trial(TM,A,dict(approve=False,why='n'))=='rejected' and TM.dial('searches_per_story')==2
assert wire.start_trial(TM,A,dict(approve=True,why='y'))=='trial' and TM.dial('searches_per_story')==1 and wire.start_trial(TM,A,dict(approve=True,why='y'))=='none'
import copy
for fixes,cost,err,days,want in ((8,3.0,0,3,('kept',1)),(16,3.0,0,3,('reversed',2)),(8,4.5,0,3,('reversed',2)),(8,3.0,1,1,('reversed',2)),(8,3.0,0,2,(None,1))):
    Z=copy.deepcopy(S)
    for i in range(days): Z['scores'][f'2026-12-0{4+i}']={'published_first_time':4,'checker_fix':fixes,'recheck_right':2,'recheck_minor_error':err}; Z['spend'][f'2026-12-0{4+i}']=cost
    TZ=wire.Team(None,Z,datetime(2026,12,8,7,tzinfo=timezone.utc)); wire.judge_trial(TZ); L=Z['budget_log'][-1]
    assert (L['what'] if L['what'] in ('kept','reversed') else None,TZ.dial('searches_per_story'))==want,(want,L)
thin={'scores':{'2026-12-01':{'published_first_time':2}},'spend':{}}; assert wire.start_trial(wire.Team(None,thin,now),A,dict(approve=True,why='y'))=='waiting'
assert wire.measure('reporter',[dict(what='checker_fix')]*3+[dict(what='published_first_time')]*2,[])==1.5 and wire.measure('engineer',[],[]) is None
assert X['costs'] and 'reporter' in next(iter(X['costs'].values())) and X['reviews'][0]['audit']['outcome']=='none' and X['reviews'][0]['team']['reporter']['goal']==1.5
# the boss's orders: only listed values, carried out, and judged on the date they set
O=lambda o,v,m='dollars_per_brief',g=0.5: dict(order=o,value=v,why='w',measure=m,target=g,days=2)
Q={'scores':{f'2026-12-0{i}':{'published_first_time':4} for i in range(1,8)},'spend':{f'2026-12-0{i}':(1.6 if i>3 else 4.0) for i in range(1,8)}}
TQ=wire.Team(None,Q,datetime(2026,12,3,7,tzinfo=timezone.utc)); g=wire.give_orders(TQ,[O('stories_a_day','99'),O('research','none')]); assert [x['order'] for x in g]==['research'] and TQ.order('research')=='none' and g[0]['due']=='2026-12-06'
TL=wire.Team(None,Q,datetime(2026,12,5,7,tzinfo=timezone.utc)); wire.judge_decisions(TL); assert Q['decisions'][0]['status']=='open'
TL=wire.Team(None,Q,datetime(2026,12,7,7,tzinfo=timezone.utc)); wire.judge_decisions(TL); assert Q['decisions'][0]['status']=='worked' and Q['decisions'][0]['result']==0.4,Q['decisions']
Q['decisions'][0].update(status='open',target=0.2); wire.judge_decisions(TL); assert Q['decisions'][0]['status']=='missed'
m=lambda r,a,g: dict(result=r,asked=a,goal=g); NA=dict.fromkeys(wire.COACHED); 
assert wire.must_decide({'reviews':[{'team':{'reporter':m(4,3,2.5),'engineer':m(.6,.5,.7)}}]},{**NA,'reporter':3.0,'engineer':.4})==['reporter']
rr.clear(); calls.clear(); script={**base(),'boss':boss('publish',c=True)}; st['orders']={'research':'none','countermeasures':'none'}; D3=datetime(2026,12,19,9,tzinfo=timezone.utc); st['spend']['2026-12-19']=0; st['pending']=[]
w=wire.run(None,st,D3,[art(9100,at=D3)]); assert not rr and 'engineer' not in calls and len(w)==1,(calls,len(w)); w[0].unlink()
for rule,cat,n_ in (('never','advisory',0),('only from an official source','news',0),('only from an official source','advisory',1)):
    st['orders']={'research':'none','single_source_stories':rule}; st['pending']=[]; script=base(); w=wire.run(None,st,D3,[art(9200+len(rule)*2+n_,cat=cat,at=D3)]); assert len(w)==n_,(rule,cat,len(w)); [x.unlink() for x in w]
# a missed target needs an order: asked again once, then on the boss's record
for second,want in ((O('daily_huddle','none'),[]),(None,['dollars_per_brief'])):
    V=dict(scores={'2026-12-19':{'published_first_time':4}},spend={'2026-12-19':4.0},seen={},pending=[]); calls.clear(); n0={'i':0}
    class Seq(list):
        def pop(s,i=0): n0['i']+=1; return {**script0,'decisions':[]} if n0['i']==1 else dict(decisions=[second] if second else [])
    script0={k:v for k,v in dict(summary='s',missed=[],sources=[],**{r:M([]) for r in wire.COACHED}).items()}; script={'review':Seq([1])}
    TV=wire.Team(None,V,D3); wire.review(TV,D3); e=V['reviews'][-1]; assert calls.count('review')==2 and e['undecided']==want and len(e['orders'])==(1 if second else 0),(calls,e)
    assert second is None or TV.order('daily_huddle')=='none'
calls.clear(); V['orders']={'daily_huddle':'none'}; V['spend']['2026-12-19']=.4; n0['i']=0; wire.review(TV,D3); assert 'huddle' not in calls and calls.count('review')==1,calls
# a pass never starts more than the money left can cover
for spent,done,want in ((0,True,12),(0,False,11),(4.2,True,5),(4.2,False,4),(7.1,True,1),(7.1,False,0),(7.3,True,1),(8.1,True,0)):
    Z=wire.Team(None,{'spend':{now.strftime('%Y-%m-%d'):spent},'scores':{},'reviewed':now.strftime('%Y-%m-%d') if done else ''},now); assert wire.affordable(Z)==want,(spent,done,wire.affordable(Z))
# money lasts the day: replay the real picks of December 18 at 74 cents a story
wire.released=REL
AT=lambda h:datetime(2026,12,18,min(h,23),59 if h==24 else 0,tzinfo=timezone.utc)
T0=lambda h,sp=0:wire.Team(None,{'spend':{'2026-12-18':sp},'scores':{}},AT(h))
assert [round(wire.released(T0(h),True),2) for h in (0,12,24)]==[2.59,5.0,7.4],[round(wire.released(T0(h),True),2) for h in (0,12,24)]
assert wire.affordable(T0(0),False)==1 and wire.affordable(T0(3),False)==2 and wire.affordable(T0(24,5.0),False)==3 and wire.affordable(T0(24,6.9))==0
ND={2:'nn',6:'UUn',8:'Unn',10:'Unn',12:'UUUUnnnn',14:'Unnn',16:'nnnn',18:'Unn',20:'Un',22:'nn',24:'nnn'}; spent,q,ran=0,[],[]
for h in range(2,25,2):
    q+=[(c,h) for c in ND.get(h,'')]; q=[x for x in q if h-x[1]<24]
    tt=T0(h,spent); most,plain=min(4,wire.affordable(tt)),wire.affordable(tt,False); done=[]
    for x in sorted(q,key=lambda x:x[0]!='U'):
        if len(done)<most and (x[0]=='U' or len(done)<plain): done.append(x)
    for x in done: q.remove(x); spent+=.65; ran.append((h,x[0]))
print('day',ran,round(spent,2)); assert spent<=8 and len(ran)>=8 and ran[-1][0]>=18 and sum(x=='U' for _,x in ran)>=4
# one event, one brief
S1=lambda i,ti,**k:dict(articles=[dict(id=i,title=ti,summary='',url='https://n.test/'+i)],urgent=False,tries=0,update_of='',why='w',to_reporter='',since='x',**k)
assert wire.same_event(S1('a','Barracuda CVE-2026-151754 exploited'),S1('b','Root access (CVE-2026-151754)')) and not wire.same_event(S1('a','CISA adds CVE-2026-1111 and CVE-2026-2222'),S1('b','CVE-2026-1111')) and not wire.same_event(S1('a','No number'),S1('b','None here'))
wt=S1('a','Barracuda zero-day'); tj=wire.Team(None,{'spend':{},'pending':[wt]},AT(9)); script={'desk':{'stories':[dict(articles=[1],kind='update',update_of='waiting-1',urgent=True,importance=5,why='w',to_reporter='')]}}
assert wire.desk(tj,[art(700)],[],AT(9))==[] and len(wt['articles'])==2 and wt['urgent']
assert tj.joined=={art(700)['id']}
# the process doesn't fight the team
wire._kev={'CVE-2026-77777':dict(cveID='CVE-2026-77777',dateAdded='2026-12-17',dueDate='2026-12-20')}
assert 'IN KEV: CVE-2026-77777' in wire.desk_prompt([dict(art(701),title='ASA CVE-2026-77777')],[],AT(9)) and 'IN KEV' not in wire.desk_prompt([art(702)],[],AT(9))
import newsroom; assert set(wire.COACHED)<=set(newsroom.TEAM) and newsroom.card('recheck').startswith('YOUR JOB CARD: standards') and newsroom.card('huddle')=='' and all(set(c)==set(newsroom.TEAM['boss']) for c in newsroom.TEAM.values())
assert all(p.startswith('YOUR JOB CARD') for r,p in prompts if r not in ('huddle','second read')),[r for r,p in prompts if not p.startswith('YOUR JOB')]
CQ=lambda ch:[{'from':'reporter','against':'desk and researcher','ruling':'upheld','changed':ch}]
assert wire.measure('desk',[{'what':'published_first_time'}],CQ(False))==0 and wire.measure('desk',[{'what':'published_first_time'}],CQ(True))==1
# planning uses what a story costs to make, not the day's overhead
PK={'spend':{'2026-12-17':9.0},'scores':{'2026-12-17':{'published_first_time':8}},'costs':{'2026-12-17':{'reporter':[8,7.2],'review':[1,1.8]}}}
assert wire.affordable(wire.Team(None,PK,AT(24)))==8
# the vendor's advisory is opened by code, tables and all, once, and only if it names the flaw
PG='<title>Acme Advisory</title><nav>CVE-2026-77777 menu menu menu menu menu</nav><p>'+'Acme has fixed a flaw in its gateway product. '*12+'</p><table><tr><th>Release</th><th>Fixed</th></tr><tr><td>7.1</td><td><b>7.1.9</b></td></tr></table><p>This advisory covers CVE-2026-77777 and nothing else at all.</p>'
hits=[]; _h=wire._html; wire._html=lambda u:hits.append(u) or PG; wire._cna_links=lambda c:['https://acme.test/adv']
v=wire.vendor_page('CVE-2026-77777'); assert v['title']=='Acme Advisory' and '7.1 | 7.1.9' in v['lines'] and not any('menu' in x for x in v['lines'])
wire.vendor_page('CVE-2026-77777'); assert len(hits)==1; assert wire.vendor_page('CVE-2026-88888') is None
st={'articles':[dict(title='Acme CVE-2026-77777',summary='s',url='https://n.test/1',source='N',category='news',published_at='2026-12-17T00:00:00+00:00')],'research':[dict(title='d',url='https://acme.test/adv',source='acme.test',kind='original')]}
_kc=wire.kev_catalog; wire.kev_catalog=lambda:{}; f,src=wire.gather(st); wire.kev_catalog=_kc; assert f.count("VENDOR'S OWN ADVISORY")==1 and '7.1 | 7.1.9' in f and 'FOUND BY THE RESEARCHER' not in f and [x['url'] for x in src].count('https://acme.test/adv')==1
L=['intro line '+str(n)+' x'*30 for n in range(200)]+['CVE-2026-77777 | 9.9.9']; e=wire.excerpt(L,{'CVE-2026-77777'},2000); assert len(e)<=2000 and '9.9.9' in e and 'intro line 0 ' in e
wire._html=_h; wire._cna_links=lambda c:[]; wire._vendor.clear()
# someone the boss leaves out of a review keeps the notes they have
_n=json.loads(wire.NOTES.read_text()); _n['engineer']=[dict(note='Keep this general engineer note',why='w',since='2026-12-18')]; wire.NOTES.write_text(json.dumps(_n))
_s,script=script,dict(review=dict(summary='s',missed=[],sources=[],**{r:M([]) for r in wire.COACHED if r!='engineer'})); V['orders']={'daily_huddle':'none'}
wire.review(wire.Team(None,V,D3),D3); _n=json.loads(wire.NOTES.read_text()); assert _n['engineer'][0]['note'].startswith('Keep this') and _n['desk']==[] and V['reviews'][-1]['team']['engineer']['assessment']=='Not reviewed today.'; script=_s
# a correction needs a second reader who doesn't know which version ran; sources keep their own dates
_u=wire.published()[-1]; SECOND[0]='ran'; _t=wire.Team(None,V,D3); _w=dict(verdict='wrong',severity='material',what_was_wrong='x',evidence=EV,correction_note='First said 1. It is 2.',**{**good,'brief':good['brief']+' It affects gateways again.'})
_sv=script; script={'recheck':_w}; _f=(wire.WIRE_DIR/f"{_u['id']}.md").read_text(encoding='utf-8'); wire.recheck(_t,_u,[],D3); assert (wire.WIRE_DIR/f"{_u['id']}.md").read_text(encoding='utf-8')==_f and 'second reader' in V['log'][-1]['detail'],V['log'][-1]
_pd=wire.page_date; wire.page_date=lambda u:'2026-12-10'; prompts.clear(); wire.recheck(_t,_u,[],D3); assert 'published Thursday, December 10, 2026' in prompts[0][1],prompts[0][1][-600:]; wire.page_date=_pd; SECOND[0]='fixed'; script=_sv
# weekdays count from the source's own date; a short CISA alert isn't a second story; no advisory on a tie
assert 'Sunday is December 6, 2026'[:20] in wire.dated('2026-12-10','back by Wednesday after an attack early Sunday') and 'Wednesday is December 9' in wire.dated('2026-12-10','Wednesday Sunday') and 'unknown' in wire.dated('','Sunday')
_h=wire._html; wire._html=lambda u:'<meta property="article:published_time" content="2026-12-10T00:59:00+09:00">'; assert wire.page_date('https://a.test/x')=='2026-12-10'; wire._html=lambda u:''; assert wire.page_date('https://a.test/kr/20261210/story')=='2026-12-10' and wire.page_date('https://a.test/none')==''; wire._html=_h
_S=lambda t,u='':{'articles':[dict(title=t,summary=u,id='x')]}
_al=_S('CISA Adds Two Known Exploited Vulnerabilities','CVE-2026-1111 A CVE-2026-2222 B'); assert wire.already_covered(_al,['x CVE-2026-1111','y CVE-2026-2222']) and not wire.already_covered(_al,['x CVE-2026-1111']) and not wire.already_covered(_S('Two flaws CVE-2026-1111 CVE-2026-2222'),['CVE-2026-1111 CVE-2026-2222'])
_v=wire.vendor_page; _got=[]; wire.vendor_page=lambda c:_got.append(c); wire.vendor_pages(_al); assert _got==[]; wire.vendor_pages(_S('Flaw CVE-2026-3333 exploited','CVE-2026-4444')); assert _got==['CVE-2026-3333']; wire.vendor_page=_v
# a day with many CISA additions is one story that names every product; a quiet day stays one per vendor
_k=wire._kev; _one=lambda n,v:dict(cveID=f'CVE-{2020+n}-100{n}',vendorProject=v,product='P'+str(n),shortDescription='Flaw.',dateAdded='2026-12-16',dueDate='2026-12-19',knownRansomwareCampaignUse='Unknown')
wire._kev={x['cveID']:x for x in [_one(n,'V'+str(n)) for n in range(6)]}; _d=datetime(2026,12,16,tzinfo=timezone.utc); _b=wire.kev_articles(_d)
assert len(_b)==1 and '6 flaws from 6 vendors' in _b[0]['title'] and all(f'V{n} P{n}' in _b[0]['summary'] for n in range(6)) and _b[0]['summary'].index('V5')<_b[0]['summary'].index('V0')
_p=wire.desk_prompt(_b,[],_d); assert all(f'V{n} P{n}' in _p.split('JUST IN:')[1] for n in range(6)); _f,_src=wire.gather({'articles':_b}); assert _f.count('Added to CISA KEV 2026-12-16')==6 and _src[0]['url']==wire.KEV_HOME
wire._kev={x['cveID']:x for x in [_one(n,'V'+str(n)) for n in range(3)]}; assert len(wire.kev_articles(_d))==3; wire._kev=_k
# the review form: one list of people; anyone left out keeps their notes
import json as _j
assert wire.REVIEW_SCHEMA['properties']['team']['type']=='array' and len(_j.dumps(wire.REVIEW_SCHEMA))<4000,len(_j.dumps(wire.REVIEW_SCHEMA))
assert wire.same_subject('Compare every sentence with its source line and keep attribution','Compare each sentence with its source line; keep scope and attribution')
assert not wire.same_subject('Compare every sentence with its source line and keep hedges','List every affected version group and say plainly when no fix exists')
assert wire.INDEX_PAGE.search('/category/vulnerabilities-threat-research') and not wire.INDEX_PAGE.search('/blog/2026/12/11/topical-story')
# people teach themselves: the right person learns, repeats sharpen the rule, excuses go to the boss
LS={'spend':{},'pending':[]}; lt=wire.Team(None,LS,AT(9)); learned.clear()
lt.log('checker_fix','Acme story','The draft said all versions.'); lt.log('recheck_material_error','Old story','Wrong fix version.')
lt.rule('B',[{'from':'reporter','against':'desk and researcher','text':'Wrong angle.'}],[dict(challenge=1,ruling='upheld',why='Facts say so.',changes_brief=True)])
lt.rule('C',[{'from':'reporter','against':'desk','text':'Fine already.'}],[dict(challenge=1,ruling='upheld',why='Yes.',changes_brief=False)])
assert {r:len(m) for r,m in wire.own_mistakes(lt.events).items()}=={'reporter':2,'checker':1,'boss':1,'desk':1,'researcher':1}
LEARN=dict(mine=True,cause='I merged two ranges.',rule='Read every version range against the advisory before filing.',repeat_of=0,tell='checker',tell_what='Check ranges against the branch list every time.')
wire.learn_all(lt); assert len(learned)==5 and set(LS['playbook'])=={'reporter','checker','boss','desk','researcher'} and all(p.startswith('YOUR JOB CARD') for p in learned)
assert 'YOUR OWN PLAYBOOK' in lt.playbook('reporter') and 'YOUR OWN PLAYBOOK' in lt.playbook('review') and lt.playbook('engineer')=='' and lt.playbook('learning')==''
LEARN={**LEARN,'rule':'Copy each version range from the advisory, then compare it again before filing.','repeat_of':1}
t2=wire.Team(None,LS,AT(11)); t2.log('checker_fix','Next','Range again.'); wire.learn_all(t2); pb=LS['playbook']['reporter']; assert len(pb)==1 and pb[0]['repeats']==1 and pb[0]['rule'].startswith('Copy each')
LEARN={**LEARN,'mine':False,'cause':'The page was cut off.'}; t3=wire.Team(None,LS,AT(13)); t3.log('checker_fix','Next','Gap.'); wire.learn_all(t3); assert len(pb)==1 and LS['log'][-1]['what']=='not_mine'
for i in range(8):
    LEARN=dict(mine=True,cause='c',rule=f'General check number {i} before handing work on.',repeat_of=0,tell='none',tell_what=''); tx=wire.Team(None,LS,AT(13)+timedelta(days=i)); tx.log('checker_fix','N','x'); wire.learn_all(tx)
assert len(LS['playbook']['reporter'])==wire.MAX_RULES and 'number 7' in LS['playbook']['reporter'][-1]['rule']
LEARN={**LEARN,'rule':'Use CVE-2026-12345 as the model for https://x.test stories.'}; tx=wire.Team(None,LS,AT(20)); tx.log('sent_back','N','x'); wire.learn_all(tx); assert 'x.test' not in json.dumps(LS['playbook'])
# first-month goal: no baseline before a week, then a target that falls to 25% less
GS={'spend':{},'scores':{}}; GT=lambda d:wire.Team(None,GS,datetime(2026,12,20,12,tzinfo=timezone.utc)+timedelta(days=d))
for i in range(7): k=GT(i).day; GS['scores'][k]={'published_first_time':5}; GS['spend'][k]=5.0
assert wire.targets(GT(6))['dollars_per_brief']==1.0 and 'cost_goal' not in GS
assert wire.targets(GT(7))['dollars_per_brief']==1.0 and GS['cost_goal']['target']==.75 and wire.targets(GT(22))['dollars_per_brief']==.88 and wire.targets(GT(60))['dollars_per_brief']==.75
print('ALL OK')

# one reading of the sources, shared by the team
assert {'reporter','checker','boss','engineer'}<=set(shared) and not {'desk','review','learning','recheck'}&set(shared),set(shared)
SC=wire._schema(a=wire._STR,v={'type':'string','enum':['x','y']},n={'type':'array','items':{'type':'integer'}},b={'type':'boolean'})
assert wire.fits(dict(a='',v='x',n=[1],b=True),SC) and not any(wire.fits(x,SC) for x in (dict(a='',v='z',n=[],b=True),dict(a='',v='x',n=['1'],b=True),dict(a='',v='x',n=[]),dict(a=None,v='x',n=[],b=True),dict(a='',v='x',n=[],b='true'),[]))
class CU: input_tokens=1000; output_tokens=0; cache_creation_input_tokens=10000; cache_read_input_tokens=100000
class CR(R): usage=CU
seen2=[]
def g2(c,p,label,schema,**k): seen2.append((bool(k['shared']),schema is None,p)); return ('not json' if k['shared'] else '{"dispute":"d"}'),CR
keep=wire.generate; wire.generate=g2; tc=wire.Team(None,{'spend':{}},AT(9))
assert tc.ask('reporter','Job.\nFACTS:\n\nAcme.\n',wire.DISPUTE_SCHEMA,'low',facts='Acme.')=={'dispute':'d'} and [s[:2] for s in seen2]==[(True,True),(False,False)] and 'Acme.' in seen2[1][2] and 'Acme.' not in seen2[0][2]
assert abs(tc.spent-2*(.004+.05+.02))<1e-6,tc.spent; wire.generate=keep
PV=wire.to_prove(dict(brief='Emails carry no link. Cisco disclosed it on December 17, 2026. Nodes crash.',action='Patch.')); assert 'no: Emails' in PV and 'December 17: Cisco' in PV and 'Nodes crash' not in PV and wire.to_prove(dict(brief='Nodes crash.',action=''))==''
for html,day in (('<b>First Published:</b><span>2026 December 16 16:00 GMT</span> Last Updated: 2026 December 17','2026-12-16'),('<meta property="article:published_time" content="2026-12-15T03:59-08:00"><script>"datePublished": "2026-12-16T16:00Z"</script>','2026-12-16'),('<meta property="article:published_time" content="2026-12-15T03:59">','2026-12-15')):
    wire._html=lambda u,h=html:h; wire._dates.clear(); assert wire.page_date('https://q.test/')==day,(day,wire.page_date('https://q.test/'))
print('SHARED OK')
