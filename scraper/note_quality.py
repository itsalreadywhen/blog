"""
note_quality.py -- editorial substance floor for daily Field Notes.

Deterministic on purpose. An LLM judge over-flags (elsewhere in this project it
false-positived on real 2024 rules and on ingested expansion content), and a
false SKIP silently loses a day of content. So instead of scoring 1-5 we assert
a few concrete substance checks; a note that fails is regenerated ONCE, stricter,
and only skipped if it still fails -- better a skipped day than a thin, generic post.

Catches reliably: truly thin notes, missing structure, no concrete specifics,
hedge-heavy filler. It does NOT judge subtle "well-formed but flat" prose -- that
needs semantic judgment, which we deliberately avoid here.

    problems = assess(body, min_words=90, require=["## Today's Action"],
                      concrete_re=re.compile(r"CVE-\\d{4}-\\d{4,7}|\\b\\d[\\d.,]*\\b"),
                      need_specifics=2)
    if problems: ...   # regenerate stricter, else skip
"""
import re

_HEDGE = re.compile(
    r"\b(it'?s important to note|in the world of|at the end of the day|"
    r"needless to say|as we all know|in today'?s landscape|ever[- ]evolving|"
    r"the fact of the matter|when it comes to|that being said|"
    r"it goes without saying|first and foremost|"
    r"not just|isn'?t just|more than just)\b",
    re.I,
)


def _words(t):
    return re.findall(r"[A-Za-z0-9']+", t or "")


def assess(text, *, min_words=90, require=(), concrete_re=None, need_specifics=2):
    """Return a list of substance problems (empty list == passes the floor).

    min_words     thinness floor on the note body (word count).
    require       markers that MUST appear (section headers, an 'At the table:' line);
                  matched case-insensitively as substrings.
    concrete_re   regex whose DISTINCT matches count as concrete specifics
                  (CVE IDs, numbers, $ amounts, dice, on-chain addresses);
                  need at least `need_specifics` of them.
    """
    problems = []
    body = text or ""
    wc = len(_words(body))
    if wc < min_words:
        problems.append(f"too thin ({wc} words < {min_words})")

    low = body.lower()
    for marker in require:
        if str(marker).lower() not in low:
            problems.append(f"missing required element {marker!r}")

    if concrete_re is not None:
        distinct = {m.group(0).lower() for m in concrete_re.finditer(body)}
        if len(distinct) < need_specifics:
            problems.append(f"not specific enough ({len(distinct)} concrete refs < {need_specifics})")

    if len(_HEDGE.findall(body)) >= 2:
        problems.append("hedge/filler phrasing")

    return problems


# --- habits (F16) -----------------------------------------------------------
# Phrases the 76-day review (2026-12-12) found in far too many posts. Goes into
# every writing prompt; habits() spots the ones code can spot.
HOUSE_STYLE = """- Never mention your source material: no "the articles don't say", "the coverage doesn't name", "reports give no version". If a detail is missing, leave it out or tell the reader where to get it ("check the vendor's advisory for the fixed build")
- Do not open by counting things ("Two things today", "Three live fires"), and do not use "Separately," or "two threads" to join stories. Start with the story itself
- Every joke and the sign-off must still be true when read literally. Do not round a claim up for the sake of a line"""

_SOURCE_TALK = re.compile(
    r"\b(articles?|coverage|reporting|summar(?:y|ies)|write-?ups?|source facts?|sources?)\s+"
    r"(?:(?:I|we)\s+(?:have|saw)\s+)?(?:do(?:es)?n['’]t|did(?:n['’]t| not)|do(?:es)? not|gives? no|names? no|lists? no)\b"
    r"|\b(?:wasn['’]t|isn['’]t|not) (?:given|named|stated) in (?:the|today['’]s) "
    r"(?:articles?|coverage|reporting|sources?)\b", re.I)
_COUNT_OPENER = re.compile(
    r"^(?:today['’]s |this week['’]s )?(?:two|three|four|five|six)\b(?! (?:years?|months?|weeks?|days?|hours?)\b)", re.I)
_THREADS = re.compile(r"\b(?:two|three|four) threads\b", re.I)


def habits(text, max_separately=0):
    """Overused phrasings in a draft (empty list = none). Worth one rewrite,
    never worth losing a post over."""
    out = []
    m = _SOURCE_TALK.search(text or "")
    if m:
        out.append(f"talks about its sources ({m.group(0)!r})")
    first = next((l.strip() for l in (text or "").splitlines()
                  if l.strip() and not l.startswith(("#", "*Issue"))), "")
    if _COUNT_OPENER.match(first):
        out.append(f"opens by counting ({first[:40]!r})")
    if len(re.findall(r"\bSeparately,", text or "")) > max_separately:
        out.append("uses 'Separately,'")
    if _THREADS.search(text or ""):
        out.append("uses 'threads' to join stories")
    return out


# --- headline case (F14) ---------------------------------------------------
# Headlines are title case. The model occasionally writes one in sentence case;
# only those (3+ ordinary lowercase words) are touched, so product spellings
# such as vCenter, npm or wp2shell are never altered.
_SMALL_WORDS = set("a an and as at but by for from in into nor of off on onto or over "
                   "per so than the to up via vs with after before".split())
_KEEP_LOWER = set("npm nginx curl sudo jscrambler systemd glibc polkit git pip".split())


def headline_case(headline):
    words = (headline or "").split(" ")
    todo = [i for i, w in enumerate(words)
            if re.fullmatch(r"[a-z]+(?:['’][a-z]+)?[:,;?!]?", w)
            and w.strip(":,;?!") not in _KEEP_LOWER
            and (w.strip(":,;?!") not in _SMALL_WORDS or i in (0, len(words) - 1))]
    if len(todo) < 3:
        return headline
    for i in todo:
        words[i] = words[i][0].upper() + words[i][1:]
    return " ".join(words)
