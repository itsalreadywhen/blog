"""What goes out on X, Bluesky and Mastodon, offline. Nothing is posted."""
import sys,os,shutil,json
from pathlib import Path
from datetime import datetime,timedelta,timezone
sys.path.insert(0,str(Path(__file__).resolve().parent.parent)); FIX=Path(__file__).resolve().parent/'fixtures'; sys.stdout.reconfigure(encoding='utf-8')
import wire,wire_social as S,post_social as P,standards_desk as D,platform_team as T
from x_thread import x_len
tmp=Path('tsoc'); shutil.rmtree(tmp,ignore_errors=True); (tmp/'_wire').mkdir(parents=True)
for f in (FIX/'_wire').glob('*.md'): shutil.copy(f,tmp/'_wire')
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
S.PER_PASS=99
# links on X: 2 from 5pm to 7am Mountain, 6 from 7am to 5pm, half of each held for important stories until 3pm
H=lambda d,h,m=0:datetime(2026,12,d,h,m,tzinfo=wire.HOME).astimezone(timezone.utc)
assert [S.share(H(*x))[0] for x in ((21,6,59),(21,7),(21,16,59),(21,17),(22,3))]==['2026-12-21 night','2026-12-21 day','2026-12-21 day','2026-12-22 night','2026-12-22 night']
def day_of(hour,stories,order=None,st=None):  # stories: 'u' urgent, else importance; returns who got a link
    st=st or {'posted':{},'ranks':{},'orders':{'x_links':order} if order else {}}; got=''
    for k,x in enumerate(stories):
        i=f's{hour}-{k}'; st['ranks'][i]=5 if x=='u' else int(x); yes=S.gets_link(st,{'id':i,'urgent':x=='u'},H(21,hour)); st['posted'][i]={'at':H(21,hour).isoformat(),'ids':{'X':{'id':i}}}; got+='y' if yes else '-'
        if yes: st['posted'][i]['x_link']=S.share(H(21,hour))[0]
    return got
assert day_of(8,'33333')=='yyy--' and day_of(8,'3333444')=='yyy-yyy' and day_of(8,'44444444')=='yyyyyy--' and day_of(16,'33333333')=='yyyyyy--'
assert day_of(2,'3334')=='y--y' and day_of(2,'uu4u')=='yy-y' and day_of(8,'uuuu33')=='yyyy--',day_of(2,'uu4u')
assert day_of(8,'344u','urgent stories only')=='---y' and day_of(8,'33444','4 a day')=='yyy--' or print(day_of(8,'33444','4 a day')) is None
z={'posted':{},'ranks':{}}; day_of(2,'44',st=z); assert day_of(8,'4',st=z)=='y'   # the night never spends the day's share
assert S.links_left({'posted':{'old':{'at':H(21,12).isoformat(),'x_link':'2026-12-21','ids':{}}}},H(21,13))==5   # a link from before this plan still counts
# 3pm: one unused link goes under the day's strongest story without one, once
fr=fresh[:3]; base_now=H(21,15,10)
def lateday(**k): return {'posted':{b['id']:{'at':b['date'].isoformat(),'ids':{'X':{'id':'x'+str(n)}}} for n,b in enumerate(fr)},'ranks':{fr[1]['id']:5},**k}
keep_dates=[b['date'] for b in fr]
for n,b in enumerate(fr): b['date']=H(21,9+n)
gone=[]; old_reply=dict(D.REPLY); D.REPLY['X']=lambda p,t:gone.append((p['id'],t)) or 'r'
v=lateday(); S.late_link(v,fr,H(21,14,59),False); assert not gone; saved=[]; S.late_link(v,fr,base_now,False,lambda:saved.append(v.get('late_link'))); S.late_link(v,fr,H(21,16),False)
assert len(gone)==1 and gone[0][0]=='x1' and gone[0][1].startswith('Full brief: https://itsalreadywhen.com/') and v['posted'][fr[1]['id']]['x_link']=='2026-12-21 day' and saved[0]=='2026-12-21 day' and S.links_left(v,H(21,16))==5,gone
gone.clear(); S.late_link(lateday(),fr,H(21,17,5),False); S.late_link(lateday(orders={'x_links':'urgent stories only'}),fr,base_now,False); S.late_link(lateday(),fr,H(22,15,5),False); assert not gone
D.REPLY['X']=lambda p,t:1/0; v=lateday(); S.late_link(v,fr,base_now,False); assert not v['posted'][fr[1]['id']].get('x_link') and v['late_link']; D.REPLY.clear(); D.REPLY.update(old_reply)
for b,d in zip(fr,keep_dates): b['date']=d
# words: whole sentences first, the checked one-liner when not even the first fits, the headline alone only as a last resort
long='A very long opening sentence that '+'goes on and on '*9+'until it ends. Short one.'; L='Attackers may already be using it on mail servers.'
assert S.words('T','Short. Next.',60,L)=='T\n\nShort. Next.' and S.words('T',long,100,L)=='T\n\n'+L and S.words('T',long,100)=='T' and S.words('T',long,30,L)=='T' and S.words('T',long,300,L).startswith('T\n\nA very')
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
# every story of a pass is on the record after the real save, and stories found already posted don't take a new one's place
four=[{**fresh[0],'id':f'pass-{i}','title':f'Pass story {i}','urgent':False,'sources':[]} for i in range(4)]; one,page=P.one,S.card
P.one=lambda k,path:{'url':'u','tags':[],'title':path.stem}; S.card=lambda path,b:__file__; S.PER_PASS=3; sent.clear()
v={**{'seen':{},'spend':{}},'last_pass':four[0]['date'].isoformat()}; S.post_new(v,four,now,False,save=lambda:wire.save_state(v,now)); wire.save_state(v,now)
disk=json.loads(wire.STATE.read_text(encoding='utf-8'))['posted']; assert [len(disk[b['id']]['ids']) for b in four]==[3,3,3,0],disk
OUT.update({c:[{'id':'9','cid':'q','text':b['title'],'at':b['date']} for b in four[:3]] for c in S.CHANNELS}); sent.clear()
v={'seen':{},'spend':{}}; S.post_new(v,four,now,False,save=lambda:wire.save_state(v,now)); assert {i for _,i in sent}=={'pass-3'} and len(sent)==3,sent
P.one,S.card=one,page
S.send=real
for b in fresh[:3]:
    post=P.one('wire',wire.WIRE_DIR/f"{b['id']}.md")
    os.environ.update(BLUESKY_HANDLE='x',BLUESKY_APP_PASSWORD='x',MASTODON_INSTANCE='x',MASTODON_ACCESS_TOKEN='x')
    for c in S.CHANNELS: S.send(c,post,b,None,True)
    S.send('X',post,b,None,True,False)
S.card(wire.WIRE_DIR/f"{fresh[0]['id']}.md",fresh[0]); shutil.copy(Path(S.tempfile.gettempdir())/f"iaw-wire-{fresh[0]['id']}.png",'soc1.png')
u=dict(fresh[-1],urgent=True); S.card(wire.WIRE_DIR/f"{u['id']}.md",u); shutil.copy(Path(S.tempfile.gettempdir())/f"iaw-wire-{u['id']}.png",'soc2.png')
print('SOCIAL OK')
