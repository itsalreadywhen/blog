"""No post is ever cut mid-sentence, and a quote post is matched to the page it links to. Offline; nothing is posted."""
import os, sys
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent)); sys.stdout.reconfigure(encoding='utf-8')
for k in ('X_API_KEY', 'X_API_SECRET', 'X_ACCESS_TOKEN', 'X_ACCESS_TOKEN_SECRET'): os.environ.setdefault(k, 'x')
import types; sys.modules.setdefault('tweepy', types.ModuleType('tweepy'))  # never called here
import platform_team as P, post_field_note_to_x as F, post_rtfm_to_x as R, post_social as S, post_to_x as I, wire_social as W
from x_thread import patch_now_thread, sentences, trim, whole, x_len

# the six that went out cut off in December 2026
NOTE28 = "Patch self-hosted HaloPSA against a public no-login exploit, require portal login and hunt for earlier access, keep PaperCut NG/MF off the internet and check it for compromise until tonight's fix, then patch ActiveMQ and Vim."
NOTE29 = "Halo says attackers are exploiting unpatched self-hosted HaloPSA; patch it and check for compromise, update mailcow's SOGo, install PaperCut's fixes, rotate Citrix Endpoint Management cloud secrets and revoke the Ansible Galaxy OAuth app."
WYO = "Wyoming Gov. Mark Gordon declared an emergency December 28; officials say some personal data of state employees and the public was stolen."
U = 'https://itsalreadywhen.com/field-notes/2026/12/28/field-note/'
T = 'HaloPSA Has a Public No-Login Exploit'
for summary in (NOTE28, NOTE29, NOTE28.replace(';', ',') * 2):
    for tweet in (F.build_tweet(summary, U, T), I.build_tweet(27, summary, U, T), R.build_tweet(T, summary, U)):
        body = tweet.split('\n\n')[0]
        assert '...' not in tweet and x_len(body) <= 260 and (body == T or body[-1] in '.!?'), tweet
assert F.build_tweet(NOTE28, U, T).startswith(T + '\n\nFull note: ')
assert F.build_tweet(NOTE29, U, T).startswith('Halo says attackers are exploiting unpatched self-hosted HaloPSA.\n\n')
assert F.build_tweet('Patch glibc today.', U, T).startswith('Patch glibc today.\n\n')
assert sentences(WYO) == [WYO] and W.words('Wyoming Declares Emergency', WYO, 240).endswith(WYO)
assert 'Gov.' not in W.words('Wyoming Declares Emergency', WYO, 60)
assert sentences('It hit Sept. 3. Next one.') == ['It hit Sept. 3.', 'Next one.']
assert whole('One. Two is long.', 8) == 'One.' and whole('Far too long for this', 5) == '' and trim('Far too long for this', 12, 'Short') == 'Short'
post = dict(title=T, summary=NOTE28 * 2, tags=['A'], url=U, campaign='c')
assert '...' not in S.bluesky_text(post) + S.mastodon_text(post) and len(S.bluesky_text(post)) <= 300
long = 'word ' * 80
th = patch_now_thread(f"x\n## Patch. Now.\n- {long}\n- Patch glibc.\n\n## Next\n")
assert len(th) == 1 and '- Patch glibc.' in th[0] and '...' not in th[0] and '+1 more' in th[0], th
assert patch_now_thread(f"x\n## Patch. Now.\n- {long}\n\n## Next\n") == []

# a quote post carries the action line, so it is matched by its link and never counted as a second post
now = datetime.now(timezone.utc); url = 'https://itsalreadywhen.com/wire/2026/12/30/0103-x/'
page = dict(kind='wire', date=now.date(), title='Linux Kernel Fixes Remote ICMP Flaw', summary='A flaw.', url=url, path=None, body='')
mk = lambda i, text, **k: dict(channel='Bluesky', id=i, at=now, text=text, reply_to='', notice=False, views=None, **k)
P.site_posts = lambda since: [dict(page)]; P.requests.get = lambda *a, **k: type('r', (), {'status_code': 200})
P.from_x = P.from_mastodon = lambda d: ({}, [])
P.from_bluesky = lambda d: ({}, [mk('1', 'Linux Kernel Fixes Remote ICMP Flaw\n\nA flaw.', page=url, quote=False), mk('2', 'Update to v7.4 and apply the rule.', page=url, quote=True), mk('3', 'Nothing we ever wrote about.', page='', quote=False)])
site, _, problems = P.collect(4)
assert [p['id'] for p in site[0]['social']['Bluesky']] == ['1', '2'] and len(problems) == 1 and 'Nothing we ever' in problems[0], problems
print('WHOLE OK')
