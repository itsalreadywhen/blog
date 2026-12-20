"""Nothing runs without the editor in chief: the sign-off, the Issue built from the Wire, and what the standards desk is shown. Offline."""
import sys, json, os, shutil, sqlite3; sys.path.insert(0, 'scraper')
from datetime import datetime, timezone, timedelta
from pathlib import Path
import wire, sign_off as S, digest as G, field_note as fn, fix_facts, standards_desk as D, platform_team as P, x_thread
T = Path('../stest'); shutil.rmtree(T, ignore_errors=True)
for d in ('_wire', '_posts', '_field_notes'): (T/d).mkdir(parents=True)
wire.WIRE_DIR, G.POSTS_DIR, fn.NOTES_DIR, S.FILE, wire.NOTES = T/'_wire', T/'_posts', T/'_field_notes', T/'sign_offs.json', T/'wire_notes.json'
wire._kev = {}; wire.vendor_page = lambda c: None
now = datetime.now(timezone.utc).replace(microsecond=0)
wire.NOTES.write_text(json.dumps({'reporter': [{'note': 'List each required step before you write the action.', 'why': 'x', 'since': 'd', 'by': 'reporter', 'repeats': 0}]}), encoding='utf-8')
def brief(h, title, **k):
    d = now - timedelta(hours=h)
    b = dict(title=title, date=d, summary=f'{title} summary.', action='Install patch ABCD-40690 and confirm build 9.4.5.', urgent=False, cves=[], beat='flaw',
             sources=[dict(title=title, url=f'https://news.test/{title[:4]}', source='News')]); b.update(k)
    wire.write_brief(wire.WIRE_DIR/f'{d:%Y-%m-%d}-{d:%H%M}-{title.lower()}.md', b)
brief(30, 'Mailbox', cves=['CVE-2026-1111'], urgent=True, advisory=dict(title='Adv', url='https://mailbox.test/adv', source='mailbox.test')); brief(60, 'Retailer'); brief(24*9, 'Ancient')
class R: stop_reason = 'end_turn'
FULL = 'Mailbox: patch ABCD-40690 is required on every 9.4.x appliance, then confirm build 9.4.5.'
rule = lambda d, changes=(), lesson='': json.dumps(dict(decision=d, why='because', changes=list(changes), lesson=lesson))
CH = dict(words='Confirm build 9.4.5', problem='The patch is missing', fix='Name patch ABCD-40690 first', evidence=FULL)
BAD = '1. **Mailbox**, CVE-2026-1111. Confirm build 9.4.5. [1]'; GOOD = '1. **Mailbox**, CVE-2026-1111. Install patch ABCD-40690, then confirm build 9.4.5. [1]'
BODY = "## This Week's Verdict\n\n" + 'Mail gateways let the mail and the attackers in. ' * 50 + '\n\n## TL;DR\n\n- One.\n\n## Patch. Now.\n\n' + BAD + '\n2. **Retailer.** Warn your buyers. [2]\n\n*Check the post.*'
reply = lambda body: 'CHANGES:\n- named the patch\nHEADLINE: Mailbox Gateways Were Open All Week Long\nSUMMARY: A dry line about mail.\nBODY:\n' + body
def model(rulings, rewrites=()):
    rulings, rewrites, seen = list(rulings), list(rewrites), []
    def g(c, p, label='', schema=None, **k):
        seen.append((label, p))
        if label == 'sign_off': return rulings.pop(0), R
        if label == 'rewrite': return rewrites.pop(0), R
        if label == 'stories_used': return '1, 2', R
        if label == 'fact_check': return reply(BODY).replace('- named the patch', '- none'), R
        return 'HEADLINE: Mailbox Gateways Were Open All Week Long\nSUMMARY: A dry line about mail.\nSOURCES: 1, 2\n' + BODY, R
    g.seen = seen; return g
go = lambda g, kind='issue', **k: S.sign_off(None, g, kind, 'Mailbox Gateways Were Open All Week Long', 'A dry line.', BODY, FULL + '\nCVE-2026-1111', S.lately(7), **k)
# approved as it came
g = model([rule('run')]); assert go(g)[2] == BODY and [s[0] for s in g.seen] == ['sign_off'] and 'ABCD-40690' in g.seen[0][1] and 'Ancient' not in g.seen[0][1] and 'YOUR JOB CARD: editor in chief' in g.seen[0][1]
assert S.load()[-1]['decision'] == 'run' and not S.load()[-1]['lesson']
# sent back, fixed, read again, approved; the lesson reaches the next writer
g = model([rule('send_back', [CH], 'Name every step the maker requires.'), rule('run')], [reply(BODY.replace(BAD, GOOD))])
assert GOOD in go(g)[2] and [s[0] for s in g.seen] == ['sign_off', 'rewrite', 'sign_off'] and 'YOU SENT THIS BACK' in g.seen[2][1] and 'named the patch' in g.seen[2][1]
assert S.load()[-1]['decision'] == 'sent back, then run' and 'Name every step the maker requires.' in S.coaching() and 'List each required step' in S.coaching()
assert S.coaching() in G.build_prompt([('t', 'u', 's', 'c', 'x', '2026-12-20')]) and S.coaching() in fn.build_prompt([('t', 'u', 's', 'c', 'x', 'd')])
assert any('The patch is missing' in r for r in wire.longer_pieces((now - timedelta(days=1)).isoformat()))
# a rewrite that invents a version is refused, and the boss sees the piece as it stands
bad = reply(BODY.replace('build 9.4.5', 'build 7.7.7')); g = model([rule('send_back', [CH]), rule('hold')], [bad, bad])
def held(g, **k):
    n = len(S.load())
    try: go(g, **k)
    except S.Held as e: assert len(S.load()) == n; return str(e)
    raise AssertionError('it ran')
assert 'held' in held(g) and 'nothing usable came back' in g.seen[-1][1]
# held at once; never approved after two send-backs; no ruling at all: nothing runs
held(model([rule('hold')])); fix = reply(BODY.replace(BAD, GOOD))
g = model([rule('send_back', [CH])] * 3, [fix, fix]); held(g); assert 'choose run or hold' in g.seen[-1][1] and 'choose run or hold' not in g.seen[0][1]
assert 'could not be asked' in held(model(['no json', 'still none']))
assert go(model(['no json', rule('run')]))
# an evergreen piece has no news record, and isn't asked about one
g = model([rule('run')]); S.sign_off(None, g, 'rtfm', 'Topic', 's', BODY); assert 'standards' in g.seen[0][1] and 'one at a time' not in g.seen[0][1]
# the whole Issue: from the Wire, sent back, fixed, linked to the Wire's story
db = sqlite3.connect(T/'a.db'); db.execute('create table articles(title, url, source, category, summary, published_at, used_in_digest)')
db.execute('insert into articles values(?,?,?,?,?,?,0)', ('Scraped one', 'https://scraped.test/1', 'Paper', 'news', 'x', now.isoformat())); db.commit(); G.DB_PATH = T/'a.db'
rows, behind = G.week_of(db); assert [r[0] for r in rows] == ['Mailbox', 'Retailer', 'Scraped one'] and len(behind) == 3, rows
G.THIN_WEEK = 2; assert len(G.week_of(db)[0]) == 2; db.close()
g = model([rule('send_back', [CH]), rule('run')], [reply(BODY.replace(BAD, GOOD))]); G.generate = g; G.git_push = lambda p: None
fix_facts.nvd_facts = lambda c, **k: [f'{x} fixed in 9.4.5' for x in c]; fix_facts.article_text = lambda u, session=None: FULL
os.environ['ANTHROPIC_API_KEY'] = 'x'; G.main(); post = next((T/'_posts').glob('*.md')); t = post.read_text(encoding='utf-8')
assert 'patch ABCD-40690' in t and 'full story](/wire/' in t and '[1]' not in t and 'https://mailbox.test/adv' in t and 'https://news.test/Reta' in t, t
assert 'full story' not in ' '.join(x_thread.patch_now_bullets(t)) and 'confirm build 9.4.5.' in x_thread.patch_now_bullets(t)[0], x_thread.patch_now_bullets(t)
assert x_thread._plain('Do it. (full stories: [1](/wire/a/), [2](/wire/b/))') == 'Do it.'
post.unlink(); G.generate = model([rule('hold')])
try: G.main(); raise AssertionError('it ran')
except S.Held: assert not list((T/'_posts').glob('*.md'))
# the standards desk reads a page beside the Wire's record and the maker's own page
page = dict(kind='issue', date=now.date(), url='u', title='t', summary='s', draft='Mailbox CVE-2026-1111', path=T/'p.md', social={}); (T/'p.md').write_text('---\ntitle: "t"\n---\nMailbox CVE-2026-1111', encoding='utf-8')
assert {b['title'] for b in D.on_the_wire(page)} == {'Mailbox', 'Retailer'} and D.RECHECK_DAYS[0] == 0
got = []; D.gather_facts = lambda text, cited, **k: got.append((cited, k)) or 'facts'; D.repost_missing = lambda *a: []
D.boss_reads, keep = lambda *a: [], D.boss_reads
D.work(lambda c, r, p, s, **k: dict(verdict='right', what_was_wrong='', evidence='', edits=[], note='', social='', channels=[]), None, {}, [page], {}, [], now, False)
assert 'https://mailbox.test/adv' in [c[1] for c in got[0][0]] and 'https://news.test/Reta' not in [c[1] for c in got[0][0]] and 'ABCD-40690' in got[0][1]['extra'][0], got
D.boss_reads = keep
# a page that ran without the boss is read by the boss, once, even after the desk passed it; what the boss found goes to the desk
page['title'] = 'Unsigned'; S.FILE.write_text('[]', encoding='utf-8'); jobs, calls = [], []
import claude_client
def live(c, p, label='', **k): calls.append(label); return rule('send_back', [CH]), R
claude_client.generate = live; data = {'reread': ['u']}
desk = lambda c, r, p, s, **k: jobs.append(p) or dict(verdict='right', what_was_wrong='', evidence='', edits=[], note='', social='', channels=[])
for _ in range(2): D.work(desk, None, data, [page], {}, [], now, False)
assert calls == ['sign_off'] and len(jobs) == 1 and 'WANTS THESE PUT RIGHT' in jobs[0] and 'The patch is missing' in jobs[0] and data['boss_read'] == ['u'], (calls, len(jobs))
owed = {'boss_read': ['u'], 'cases': [dict(url='u', status='refused', page_wrong=True), dict(url='u', status='right')]}; assert D.unsigned(page, owed, now) and not D.unsigned(page, {'boss_read': ['u']}, now)
S.remember('issue', 'Unsigned', 'run', 'fine', at=now); assert not D.unsigned(page, {}, now)
S.FILE.write_text('[]', encoding='utf-8'); claude_client.generate = lambda *a, **k: ('no json', R); data = {}; D.work(desk, None, data, [page], {}, [], now, False); assert not data.get('boss_read') and data['reread'] == ['u']  # no answer: asked again
# the rest of a thread is read with its first post
site = [dict(kind='issue', date=now.date(), title='Mailbox Gateways Were Open All Week Long', summary='A dry line about mail.', url='https://itsalreadywhen.com/x/', path=None, body='')]
post = lambda i, text, to='', **k: dict(channel='X', id=i, at=now - timedelta(minutes=30 - int(i)), text=text, reply_to=to, notice=False, views=1, **k)
P.site_posts = lambda since: site; P.requests.get = lambda *a, **k: type('r', (), {'status_code': 200})
P.from_x = lambda d: ({}, [post('3', 'Patch. Now. (2/2) Barely a thing to do here, but it is long enough to be read as one.', '2'), post('2', 'Patch. Now. (1/2) Mailbox: confirm build 9.4.5, says the thread, and nothing about the patch.', '1'), post('1', 'Mailbox Gateways Were Open All Week Long'), post('4', 'A reply to somebody else entirely, which is nothing to do with any page.', '99')])
P.from_bluesky = P.from_mastodon = lambda d: ({}, [])
s, _, problems = P.collect(4); x = s[0]['social']['X']; assert len(x) == 1 and x[0]['text'].count('next in the thread') == 2 and x[0]['text'].index('(1/2)') < x[0]['text'].index('(2/2)') and not any('matches no page' in p for p in problems), (x, problems)
print('SIGN OFF OK')
