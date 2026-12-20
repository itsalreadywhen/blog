"""The morning Field Note, built from the Wire. Offline: no Claude calls, no network."""
import sys, json, shutil; sys.path.insert(0, 'scraper')
from datetime import datetime, timezone, timedelta, date
from pathlib import Path
import wire, field_note as fn, fix_facts, sign_off
T = Path('../ftest'); shutil.rmtree(T, ignore_errors=True); (T/'_wire').mkdir(parents=True); (T/'_field_notes').mkdir()
sign_off.FILE = T/'sign_offs.json'; wire.WIRE_DIR = T/'_wire'; fn.NOTES_DIR = T/'_field_notes'
now = datetime.now(timezone.utc).replace(microsecond=0); today = datetime.now(fn.MT).date()
def brief(h, title, **k):
    d = now - timedelta(hours=h)
    b = dict(title=title, date=d, summary=f'{title} summary.', action='Update to 4.5.6.', urgent=False, cves=[], beat='flaw',
             sources=[dict(title='CISA', url='https://www.cisa.gov/kev', source='CISA KEV'), dict(title=title, url=f'https://news.test/{title[:4]}', source='News')]); b.update(k)
    wire.write_brief(wire.WIRE_DIR/f'{d:%Y-%m-%d}-{d:%H%M}-{title.lower()}.md', b)
K = lambda c, v, added, due: dict(cveID=c, vendorProject=v, product='Box', shortDescription='x', dateAdded=added.isoformat(), dueDate=due.isoformat(), knownRansomwareCampaignUse='Unknown')
utc = now.date(); D = timedelta(days=1)
wire._kev = {v['cveID']: v for v in (K('CVE-2026-1111', 'Acme', utc, today+2*D), K('CVE-2026-2222', 'Brook', utc, today+D), K('CVE-2026-3333', 'Old', utc-40*D, today-D), K('CVE-2026-4444', 'Late', utc, today+9*D))}
assert fn.from_the_wire(now) == ([], [])  # nothing ran: main falls back to the scraped articles
brief(30, 'Yesterday'); brief(5, 'Plain'); brief(9, 'Acme', urgent=True, cves=['CVE-2026-1111'], advisory=dict(title='Adv', url='https://acme.test/adv', source='acme.test'))
(T/'_field_notes'/f'{today-D}-field-note.md').write_text('---\ntitle: x\n---\n\n## Today\'s Action\nPatch CVE-2026-4444.\n\n## Resources\nhidden\n', encoding='utf-8')
(T/'_field_notes'/f'{today}-field-note.md').write_text('---\ntitle: x\n---\nTODAY', encoding='utf-8')
rows, b = fn.from_the_wire(now); names = [r[0] for r in rows]
assert names[:2] == ['Acme', 'Plain'] and len(rows) == len(b) == 3 and 'Brook' in names[2], names  # urgent first; uncovered KEV added; covered, told and old left out
said = fn.earlier_notes(3); assert len(said) == 1 and 'CVE-2026-4444' in said[0] and 'hidden' not in said[0]
assert [s[1] for s in fn.original_sources(b)] [:2] == ['https://acme.test/adv', 'https://news.test/Plai'] and all('cisa.gov' not in s[1] for s in fn.original_sources(b))
out = fn.link_items('- **A:** do it. [1]\n- **B:** y [2,1]\n- **C:** z [3] [77]', rows); assert out.count('/wire/') == 3 and '[77]' not in out and '[3]' not in out and 'full stories' in out, out
dl = fn.deadlines(today); assert 'Acme Box (CVE-2026-1111)' in dl and 'Brook' in dl and 'Old' not in dl and 'Late' not in dl and dl.index('Brook') < dl.index('Acme'), dl
wire._kev, keep = {}, wire._kev; assert fn.deadlines(today) == ''; wire._kev = keep
# the whole run, with a checker that changes nothing
(T/'_field_notes'/f'{today}-field-note.md').unlink(); asked = []
NOTE = """SUMMARY: Patch Acme gateways first, then check for Brook boxes.
HEADLINE: Acme Gateways Need Version 4.5.6 This Morning
SOURCES: 1, 3

## Today's Field Note
""" + 'Attackers are inside Acme gateways and the fix is out, so start there. ' * 6 + """

## Today's Action
- **Acme gateways:** Update to 4.5.6 (CVE-2026-1111). [1]
- **Brook boxes:** Find them and follow the maker's advisory. [3]

*Patch first, then coffee.*"""
def generate(c, p, label='', **k):
    asked.append((label, p))
    class R: stop_reason = 'end_turn'
    if label == 'sign_off': return json.dumps(dict(decision='run', why='fine', changes=[], lesson='')), R
    if label == 'fact_check':
        assert '[1]' in p and 'square brackets' in p
        return 'CHANGES:\n- none\nHEADLINE: Acme Gateways Need Version 4.5.6 This Morning\nSUMMARY: Patch Acme gateways first, then check for Brook boxes.\nBODY:\n' + NOTE.split('\n\n', 1)[1], R
    return NOTE, R
fn.generate = generate; fn.git_push = lambda p: None
fix_facts.nvd_facts = lambda c, **k: [f'{x} fixed in 4.5.6' for x in c]; _at = fix_facts.article_text; fix_facts.article_text = lambda u, session=None: 'Acme fixed CVE-2026-1111 in 4.5.6.'; wire.vendor_page = lambda c: None
import os; os.environ['ANTHROPIC_API_KEY'] = 'x'; fn.main()
t = (T/'_field_notes'/f'{today}-field-note.md').read_text(encoding='utf-8')
assert 'full story](/wire/' in t and '## CISA Deadlines' in t and 'acme.test/adv' in t and '[1]' not in t and t.index('CISA Deadlines') < t.index('## Resources') < t.index('## Sources') < t.index('*Patch first'), t
assert 'CVE-2026-4444' in asked[0][1] and 'THE LAST DAY' in asked[0][1]
assert fn.link_items('do it. [1] [2]', rows).count('full stories') == 1 and 'CVE-2026-1111' in fn.official_records(b)[0] and 'deadline' in fn.official_records(b)[0]
assert 'CVE-2026-2222' not in t.split('## Resources')[1].split('## Sources')[0] or 'CVE-2026-2222' in NOTE
h = fix_facts._Paragraphs(); h.feed('<p>'+'A long enough paragraph about the fix. '*3+'</p><table><tr><th>Product</th><th>Fix</th></tr><tr><td>Box</td><td><p>Upgrade to 10.3.0.105</p></td></tr></table>'); h.close(); assert 'Box | Upgrade to 10.3.0.105' in h.parts, h.parts
Q = lambda h: fix_facts.parse_check('CHANGES:\n- none\nHEADLINE: ' + h + '\nSUMMARY: s\nBODY:\nx')[1]
assert Q('"Whole line quoted"') == 'Whole line quoted' and Q('Warn about "fixes"') == 'Warn about "fixes"'
wire._kev = {c: K(c, 'Acme', utc, today) for c in ('CVE-2026-1111', 'CVE-2026-1112')}; assert 'CVE-2026-1112' in fn.official_records(b)[0]
h = fix_facts._Paragraphs(); h.feed('<ul><li>Menu item</li></ul><p>The exposed information varies and may include:</p><ul><li>Names</li><li>Social Security numbers.</li></ul><p>'+'Then a normal paragraph follows here. '*2+'</p><ul><li>Share</li></ul>'); h.close()
assert 'Social Security numbers.' in h.parts and 'Names' in h.parts and 'Menu item' not in h.parts and 'Share' not in h.parts, h.parts
class RQ:
    status_code = 200; encoding = 'utf-8'; text = '<p>' + '</p><p>'.join(f'Paragraph {n} says nothing useful about this at all, sadly.' for n in range(400)) + '</p><table><tr><td>Box</td><td>Upgrade to 10.3.0.105 or later</td></tr></table>'
    def raise_for_status(self): pass
class SS:
    def get(self, *a, **k): return RQ()
x = _at('https://a.test', SS()); assert len(x) <= fix_facts.MAX_ARTICLE_CHARS and '10.3.0.105' in x and 'Paragraph 0 ' in x
assert [a for a, _ in asked] == ['field_note', 'fact_check', 'sign_off'] and sign_off.load()[-1]['kind'] == 'note'
print('FIELD NOTE OK')
