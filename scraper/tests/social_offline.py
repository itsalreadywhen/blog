import sys,os,shutil,json
from pathlib import Path
from datetime import datetime,timedelta,timezone
sys.path.insert(0,'w/scraper'); sys.stdout.reconfigure(encoding='utf-8')
import wire,wire_social as S,post_social as P,standards_desk as D,platform_team as T
from x_thread import x_len
tmp=Path('tsoc'); shutil.rmtree(tmp,ignore_errors=True); (tmp/'_wire').mkdir(parents=True)
for f in Path('wd/_wire').glob('*.md'): shutil.copy(f,tmp/'_wire')
wire.WIRE_DIR=tmp/'_wire'; wire.STATE=tmp/'s.json'; D.LEDGER=tmp/'c.yml'
B=wire.published(); sent=[]; down=set()
for b in B:
    for room in (262,285,440):
        t=S.words(b['title'],b['summary'],room); body=t.split('\n\n',1)[1] if '\n\n' in t else ''
        assert x_len(t)<=room and (not body or b['summary'].startswith(body)) and '...' not in t and (not body or body[-1] in '.!?"”'),t
assert S.sentences('The U.S. Navy said so. Acme Inc. agreed. Done.')==['The U.S. Navy said so.','Acme Inc. agreed.','Done.'],S.sentences('The U.S. Navy said so. Acme Inc. agreed. Done.')
links=[]
def fake(c,post,b,pic,dry,linked=True):
    links.append((c,b["id"],linked))
    if c in down: raise RuntimeError('429')
    assert Path(pic).exists(); sent.append((c,b['id'])); return {'id':f'{c}-{b["id"]}','cid':'c'}
OUT={c:[] for c in S.CHANNELS}; looked=[]; S.on_network=lambda c,since:looked.append(c) or list(OUT[c])  # what each network already shows
real=S.send; S.send=fake; S.live=lambda u:True; S.time.sleep=lambda s:None
PP=S.PER_PASS; S.PER_PASS=99
now=max(b['date'] for b in B)+timedelta(minutes=10); fresh=[b for b in B if now-b['date']<=S.FRESH]
st={'seen':{},'pending':[],'spend':{}}
down.add('X'); S.post_new(st,B,now,False); n=len(fresh); assert len(sent)==2*n,(len(sent),n)
down.clear(); S.post_new(st,B,now,False); assert len(sent)==3*n and len(set(sent))==3*n
S.post_new(st,B,now,False); assert len(sent)==3*n                         # never twice
# a run cut off after posting but before noting it: we look first, and don't post again
f0=fresh[0]; t0=f0['title'].rstrip('.').replace('\u2019',"'"); OUT['X']=[{'id':'77','text':t0.replace('&','&amp;')+'\n\nmore'}]; OUT['Bluesky']=[{'id':'at://b','cid':'q','text':t0+'\n\nmore'}]; sent.clear()
v={'seen':{}}; S.post_new(v,[f0],now,False); assert sent==[('Mastodon',f0['id'])] and v['posted'][f0['id']]['ids']['X']=={'id':'77'} and v['posted'][f0['id']]['ids']['Bluesky']=={'id':'at://b','cid':'q'},(sent,v)
# the same when the network took the post but the answer got lost
v={'seen':{},'posted':{f0['id']:{'at':now.isoformat(),'ids':{},'tries':{'X':1}}}}; sent.clear(); S.post_new(v,[f0],now,False); assert ('X',f0['id']) not in sent
for c in OUT: OUT[c]=[]
# a network we can't read: wait, don't risk a second post; then go when it can be read
S.on_network=lambda c,s:1/0; v={'seen':{}}; sent.clear(); S.post_new(v,[f0],now,False); S.post_new(v,[f0],now,False); assert not sent and not v['posted'][f0['id']]['ids']
S.on_network=lambda c,since:looked.append(c) or list(OUT[c]); S.post_new(v,[f0],now,False); assert len(sent)==3
# a brief from this very pass can't be out yet, so nothing is read (X charges for reading)
looked.clear(); sent.clear(); S.post_new({'seen':{},'last_pass':f0['date'].isoformat()},[f0],now,False); assert len(sent)==3 and not looked
# the try is on disk before the post, and the result right after it
disk=[]; v={'seen':{},'last_pass':f0['date'].isoformat()}; S.post_new(v,[f0],now,False,save=lambda:disk.append(json.dumps(v['posted'][f0['id']]))); assert json.loads(disk[0])['tries']=={'X':1} and not json.loads(disk[0])['ids'] and 'X' in json.loads(disk[1])['ids'] and len(disk)==6,disk
for order,want in (('urgent stories only',sum(bool(b.get('urgent')) for b in fresh)),('none',0)):
    sent.clear(); S.post_new({'seen':{},'orders':{'social_posts':order}},B,now,False); assert len(sent)==3*want,(order,len(sent),want)
sent.clear(); S.live=lambda u:False; S.post_new({'seen':{}},B,now,False,wait=0); assert not sent; S.live=lambda u:True
# three at a time, urgent first, and only so many links a day on X
S.PER_PASS=PP; many=[{**fresh[0],'id':fresh[0]['id'],'urgent':False}]; sent.clear(); z={'seen':{}}; S.post_new(z,B,now,False); assert len({i for _,i in sent})==min(3,n); urg=[b['id'] for b in fresh if b.get('urgent')]; assert not urg or sent[0][1]==urg[0]
for _ in range(20): S.post_new(z,B,now,False)
assert len(sent)==3*n and len(set(sent))==3*n
S.PER_PASS=99; S.X_LINKS_A_DAY=1; links.clear(); S.post_new({'seen':{}},B,now,False); xl=[(i,l) for c,i,l in links if c=='X']; assert all(l for i,l in xl if i in urg) and sum(l for i,l in xl if i not in urg)<=1 and any(not l for i,l in xl),xl
S.X_LINKS_A_DAY=8
# a network that keeps failing is given up after three tries
down.add('X'); q={'seen':{}}; [S.post_new(q,fresh[:1],now,False) for _ in range(5)]; assert list(q['posted'].values())[0]['tries']['X']==3; down.clear()
# a corrected brief: one reply per network, once
told=[]; D.REPLY={c:(lambda p,t,c=c:told.append((c,p['id'],t)) or 'r') for c in S.CHANNELS}
fresh[0]['corrected']='December 19: This brief first said 9.1. The fix is 9.2.'
S.correct(st,B,False); S.correct(st,B,False); assert len(told)==3 and told[0][2]=='Correction: This brief first said 9.1. The fix is 9.2.',told
# corrected again: told again. A network that refuses gets three tries, then the publisher hears of it
fresh[0]['corrected']='December 20: And the deadline is the 22nd.'; S.correct(st,B,False); assert len(told)==6
D.REPLY['X']=lambda p,t:1/0; fresh[0]['corrected']='December 21: Third note.'; told.clear(); st['log']=[]; [S.correct(st,B,False,now) for _ in range(5)]; assert len(told)==2 and st['posted'][fresh[0]['id']]['corrected_tries']['X']==3 and [e['what'] for e in st['log']]==['correction_unsent']
def dup(p,t): raise RuntimeError('403 You are not allowed to create a Tweet with duplicate content.')
D.REPLY['X']=dup; fresh[0]['corrected']='December 21: Fourth note.'; S.correct(st,B,False,now); assert st['posted'][fresh[0]['id']]['corrected']['X']=='already there' and len(st['log'])==1
fresh[0].pop('corrected')
# numbers and the order
st['posted'][fresh[0]['id']]['X_numbers']={'views':40,'likes':1}; st['scores']={now.strftime('%Y-%m-%d'):{'published_first_time':4}}
assert wire.results(st,[now.strftime('%Y-%m-%d')])['x_views_per_post']==40; print(wire.social_record(st).splitlines()[0])
st['scores'][now.strftime('%Y-%m-%d')]['published_first_time']=8; st['posted'].update({f'old{i}':dict(at=now.isoformat(),ids={},X_numbers={'views':1}) for i in range(20)})
tm=wire.Team(None,st,now); assert tm.order('social_posts')=='every story'
wire.give_orders(tm,[dict(order='social_posts',value='urgent stories only',why='w',measure='x_views_per_post',target=60,days=3)]); assert tm.order('social_posts')=='urgent stories only'
wire.save_state(st,now); assert json.loads(wire.STATE.read_text(encoding='utf-8'))['posted']
# the platform check knows the Wire
T.ROOT=tmp; pages=T.site_posts(now.date()-timedelta(days=2)); assert len(pages)==len(B) and all(p['draft'].strip() and p['kind']=='wire' for p in pages); print(pages[0]['url'])
assert D.repost_missing([{**pages[0],'social':{}}],{'Mastodon':1},now+timedelta(days=1),True)==[]
S.send=real
for b in fresh[:3]:
    post=P.one('wire',wire.WIRE_DIR/f"{b['id']}.md")
    os.environ.update(BLUESKY_HANDLE='x',BLUESKY_APP_PASSWORD='x',MASTODON_INSTANCE='x',MASTODON_ACCESS_TOKEN='x')
    for c in S.CHANNELS: S.send(c,post,b,None,True)
    S.send('X',post,b,None,True,False)
S.card(wire.WIRE_DIR/f"{fresh[0]['id']}.md",fresh[0]); shutil.copy(Path(S.tempfile.gettempdir())/f"iaw-wire-{fresh[0]['id']}.png",'soc1.png')
u=dict(fresh[-1],urgent=True); S.card(wire.WIRE_DIR/f"{u['id']}.md",u); shutil.copy(Path(S.tempfile.gettempdir())/f"iaw-wire-{u['id']}.png",'soc2.png')
print('SOCIAL OK')
