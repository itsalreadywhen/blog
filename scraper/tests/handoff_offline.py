"""Does what one person learns about a story reach the next person? Offline, no Claude calls."""
exec(open(__file__.replace('t_hand','t_boss').replace('handoff_offline','wire_offline'),encoding='utf-8').read().split('# publish + boss overrides urgent')[0])
S=lambda role:[p for r,p in prompts if r==role]
def go(st,at,arts,**over):
    global script; prompts.clear(); calls.clear(); script={**base(),**over}; return wire.run(None,st,at,arts)
wire.TIPS=0
st=dict(seen={"z":"x"},pending=[],spend={})
# the boss sees the doubt, the fix and what is still open; the second check sees the boss's order
w=go(st,now,[art(1)],checker={**ok,'changes':['Count was 1,300; facts say 1,200.'],'unconfirmed':'Only Acme gives the count.'},boss=[boss('revise','Lead with the fix.'),boss('publish')])
b=S('boss')[0]; assert len(w)==1 and all(x in b for x in ('picked because w','Unsure about the host count','Count was 1,300','Only Acme gives the count','Fixed build confirmed')),b[-2500:]
assert 'Editor in chief ordered: Lead with the fix.' in S('checker')[1] and 'Editor in chief ordered' not in S('checker')[0] and 'Count was 1,300' in S('reporter')[1]
first=w[0].stem; assert any('Lead with the fix' in x for x in st['files'][first])
# a held story keeps the reason for its next try
w=go(st,step(1),[art(2)],checker={**ok,'verdict':'hold','hold_reason':'Two dates conflict.'}); assert not w and len(st['pending'])==1
w=go(st,step(2),[],); assert len(w)==1 and 'Fact checker held it: Two dates conflict.' in S('reporter')[0] and 'Two dates conflict.' in S('boss')[0]
# an update starts from the earlier story's file
w=go(st,step(3),[art(3)],desk={'stories':[pick([1],u=first,k='update')]}); assert len(w)==1 and "From the earlier brief's file" in S('reporter')[0] and 'Only Acme gives the count' in S('reporter')[0]
# what the boss turns down reaches the desk
go(st,step(4),[art(4)],boss={**boss('kill'),'reason':'Marketing dressed as research.'}); go(st,step(5),[art(5)],desk={'stories':[]}); assert 'TURNED DOWN LATELY' in S('desk')[0] and 'Marketing dressed as research.' in S('desk')[0]
# a colleague's tip is read on the next job, once, until your own checklist covers it or two days pass
tip='When a source is updated later, date the claim to that update.'
go(st,step(6),[art(6)],checker={**ok,'to_reporter':tip}); go(st,step(7),[art(7)]); assert S('reporter')[0].count(tip)==1 and tip not in S('checker')[0]
T2=wire.Team(None,st,step(7)+timedelta(hours=49)); assert tip not in T2.inbox('reporter')
n=wire.load_notes(); n['reporter']=[dict(note='Date each claim to the update when a source is updated later.',why='w',since='x',by='boss')]; wire.save_notes(n); go(st,step(8),[art(8)]); assert tip not in S('reporter')[0]
# the file survives a save, stays short, and is gone from nobody's view
wire.save_state(st,step(8)); assert first in json.loads(wire.STATE.read_text())['files']
f=[]; [wire.jot(f,'x','y'*900) for _ in range(40)]; assert len(f)==18 and max(map(len,f))<460
print('HANDOFF OK')
