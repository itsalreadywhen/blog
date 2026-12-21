"""The standards desk: corrections, retractions and their replies, offline."""
import sys,json,shutil,copy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent)); FIX=Path(__file__).resolve().parent/'fixtures'
from datetime import datetime,timezone,date
import yaml, standards_desk as D, platform_team as P
T=Path('dtest'); shutil.rmtree(T,ignore_errors=True); T.mkdir(); D.LEDGER=T/'_data/corrections.yml'; D.sign_off.FILE=T/'sign_offs.json'
src=FIX/'2026-12-18-field-note.md'; raw=src.read_text(encoding='utf-8')
now=datetime(2026,12,19,17,30,tzinfo=timezone.utc)
FACTS='The vendor says the flaw affects version 9.1.5 and earlier, and that version 9.1.6 fixes the problem for all customers. Attackers used it.'
Q='version 9.1.6 fixes the problem for all customers'
def page(settled=()):
    f=T/'2026-12-18-field-note.md'; f.write_text(raw,encoding='utf-8'); fm=yaml.safe_load(raw.split('---',2)[1])
    po=lambda c:[dict(channel=c,id=c+'1',cid='c',text='t')]
    return dict(kind='field_note',path=f,date=date(2026,12,18),title=fm['title'],summary=fm['summary'],url='https://itsalreadywhen.com/field-notes/2026/12/18/field-note/',social={c:po(c) for c in D.CHANNELS},settled=list(settled),facts=FACTS)
w=page()['summary'].split()[0]
base=dict(verdict='correct',what_was_wrong='x',evidence=Q,edits=[dict(find=w,replace='Vendor 9.1.6')],note='This note first said 9.1.5. The fix is 9.1.6.',social='we first said 9.1.5 fixes it. The fix is 9.1.6.',channels=['X','Mastodon'])
ok=dict(approve=True,why='y',note=base['note'],social=base['social'],lesson='')
sent=[]; D.REPLY={c:(lambda c:lambda p,t:(sent.append((c,p['id'],t)),'id')[1])(c) for c in D.CHANNELS}
D.repost_missing=lambda *a:[]; D.unsigned=lambda *a:False  # the boss reading unsigned pages: sign_off_offline.py
NVD={}; DOWN=[]; D.time.sleep=lambda s:None; D.nvd_facts=lambda c,**k:[] if DOWN else [f'{x}: {NVD.get(x,"a flaw")}' for x in c]
def go(case,ruling=ok,second='no',live=True,settled=(),data=None,findings=(),whole=True):
    sent.clear(); asked.clear(); D.LEDGER.unlink(missing_ok=True); pg=page(settled); data={} if data is None else data
    def ask(c,role,prompt,schema,**k):
        asked.append(role); r={'standards editor':case,'second reader':dict(main_claim='m',holds=second,why='w'),'boss':ruling}[role]
        assert set(r)==set(schema['required']); return copy.deepcopy(r)
    c=D.work(ask,None,data,[pg],D.CHANNELS,list(findings),now,live,pages=[pg] if whole else None); return c[-1] if c else None,pg['path'].read_text(encoding='utf-8'),data
asked=[]
c,t,d=go(base); assert c['status']=='done',c['problems']; assert '*Correction, December 19: This note first said 9.1.5.' in t and [s[0] for s in sent]==['X','Mastodon'] and sent[0][2].startswith('Correction to our December 18 post: we first') and t.count('Vendor 9.1.6')>=2 and yaml.safe_load(D.LEDGER.read_text())[0]['kind']=='correction'
assert t.split('## Resources')[1]==raw.replace('\r\n','\n').split('## Resources')[1]; json.dumps(d)
c,t,_=go(base,live=False); assert c['status']=='test' and t==raw.replace('\r\n','\n') and not sent and not D.LEDGER.exists()
c,t,_=go(base,ruling={**ok,'approve':False}); assert c['status']=='refused' and not sent and t==raw.replace('\r\n','\n')
for ch,bad in (({'evidence':'this sentence is not found anywhere in those facts'},'word for word'),({'edits':[dict(find='zzz nothing',replace='a')]},"doesn't match"),({'edits':[]},'no edits'),({'edits':[dict(find=w,replace='CVE-2026-999999')]},'CVE'),({'edits':[dict(find=w,replace='Vendor 8.8.8')]},'versions')):
    c,t,_=go({**base,**ch}); assert c['status']=='held' and bad in ' '.join(c['problems']) and not sent,(ch,c['problems'])
for n in (dict(note='See https://x.test now'),dict(social='a'*260),dict(note='a \u2014 b')):
    c,_,_=go(base,ruling={**ok,**n}); assert c['status']=='held' and not sent,n
R={**base,'verdict':'retract','edits':[],'channels':[]}
c,t,_=go(R); assert c['status']=='done' and 'title: "Retracted: ' in t and 'retracted: true' in t and '*Retracted, December 19:' in t and [s[0] for s in sent]==D.CHANNELS and sent[0][2].startswith('Retraction of our'),c
for s in ('partly','yes'):
    c,t,_=go(R,second=s); assert c['status']=='held' and not sent and 'second reader' in c['problems'][0]
d={'cases':[{'status':'done','at':'2026-12-19T01:00'}]*D.MAX_A_DAY}; c,_,_=go(base,data=d); assert c['status']=='held' and f'already {D.MAX_A_DAY}' in c['problems'][0]
# a post that contradicts a page that is already right: no page change, no repeat once settled
F=[dict(url=page()['url'],severity='wrong',channel='Bluesky',problem='says both')]; body=D._draft_from_post(raw)[1]; q=' '.join(max(body.split('\n'),key=len).split()[:12])
A={**base,'social':'we first tied both flaws to the breach. Only one is.','evidence':q,'edits':[],'note':'','channels':['Bluesky']}; data={'reread':[page()['url']]}
c,t,_=go(A,ruling={**ok,'note':'','social':A['social']},findings=F,whole=False,data=data); assert c['status']=='done' and [s[0] for s in sent]==['Bluesky'] and t==raw.replace('\r\n','\n'),c
c,_,_=go(A,findings=F,whole=False,settled=['Bluesky'],data={'reread':[page()['url']]}); assert c is None and not sent
c,_,_=go({**base,'verdict':'right'}); assert c['status']=='right' and asked==['standards editor']
c,t,_=go(base,ruling={**ok,'note':'This note first said 9.1 was fixed. The fix is 9.1.6.','social':'Correction: we first said 9.1.5 fixes it. It is 9.1.6.'}); assert c['status']=='done' and 'post: we first' in sent[0][2],c
c,t,_=go(base,ruling={**ok,'note':''}); assert c['status']=='done' and c['note']==base['note']
c,t,_=go(base,ruling={**ok,'note':'See https://x.test'}); assert c['status']=='held' and asked.count('boss')==4
# the official record beats an article: a right number is never 'corrected'
sc=dict(edits=[dict(find='CVE-2026-152654 (CVSS 9.8)',replace='CVE-2026-152654 (CVSS 9.6)')],note='This note first said 9.8. The score is 9.6.',evidence=Q); RN={**ok,'note':sc['note'],'social':''}; FACTS+=' It scored 9.6.'
NVD['CVE-2026-152654']='CVSS 9.8 (psirt)'; c,t,_=go({**base,**sc,'channels':[]},ruling=RN); assert c['status']=='held' and 'official record supports' in ' '.join(c['problems']),c
NVD['CVE-2026-152654']='CVSS 9.6 (psirt)'; c,t,_=go({**base,**sc,'channels':[]},ruling=RN); assert c['status']=='done' and 'CVSS 9.6' in t,c
NVD.clear(); DOWN.append(1); c,t,_=go({**base,**sc,'channels':[]},ruling=RN); assert c['status']=='held' and 'could not be read' in ' '.join(c['problems']); DOWN.clear()
def boom(p,t): raise RuntimeError
D.REPLY['X']=boom; c,t,_=go(base); assert c['replies']=={'X':'failed: RuntimeError','Mastodon':'id'}
# a refused correction is tried on the next two days, then given up, and the report says so each day
def no(p,t): raise RuntimeError('500')
D.REPLY['X']=no; c,_,data=go(base); assert c['unsent']['X']['tries']==1; json.dumps(data['cases'][-1]['unsent'])
for want in ('tried again tomorrow','after three tries','after three tries',None): data['problems']=[]; D.retry_unsent(data); assert (want is None and not data['problems']) or want in data['problems'][0],(want,data['problems'])
c,_,data=go(base); D.REPLY['X']=lambda p,t:(sent.append(('X',p['id'],t)),'id')[1]; data['problems']=[]; sent.clear(); D.retry_unsent(data); assert [s[0] for s in sent]==['X'] and not data['problems'] and not data['cases'][-1]['unsent'] and sent[0][2].startswith('Correction to our'); D.retry_unsent(data); assert len(sent)==1
# the page says when it was corrected, once; an Issue says it in a way its feed, which makes the newsletter, doesn't repeat
pg=page(); c=dict(base,verdict='correct'); one=D.new_page(pg,c,'December 19'); assert one.count('last_modified_at: ')==1
pg['path'].write_text(one.replace('Vendor 9.1.6',w),encoding='utf-8'); assert D.new_page(pg,c,'December 20').count('last_modified_at: ')==1
(T/'_posts').mkdir(); f=T/'_posts/2026-12-18-x.md'; f.write_text(raw,encoding='utf-8'); i=D.new_page(dict(pg,path=f),c,'December 19'); assert 'corrected_on: ' in i and 'last_modified_at' not in i
# a refusal sends the correction back once, with the reason; the second version can run
says=[{**ok,'approve':False,'why':'name the version'},ok]; asked.clear(); sent.clear(); seen=[]
def ask2(c,role,prompt,schema,**k): asked.append(role); seen.append(prompt); return copy.deepcopy(base if role=='standards editor' else says.pop(0))
pg=page(); c=D.work(ask2,None,{},[pg],D.CHANNELS,[],now,True,pages=[pg])[-1]; assert c['status']=='done' and asked==['standards editor','boss']*2 and 'meet this objection: name the version' in seen[2] and len(sent)==2,(c,asked)
# both who judge a post see the words on its card; a wrong card with right text was once cleared because nobody showed it to them
pg=page(); pg['draft']='d'; pg['social']['X'][0]['card']='9.0 Highest score'; saw=[]
D.examine(lambda c,r,p,s,**k:saw.append(p),None,pg,'f',now,'X: the card is wrong'); D.rule(lambda c,r,p,s,**k:saw.append(p),None,pg,{**base,'page_wrong':False},'f',None,now)
assert len(saw)==2 and all('- X: t\n  words on the card: 9.0 Highest score\n- Bluesky: t' in p for p in saw)
print('DESK OK')
