"""
x_thread.py -- helpers shared by the X posters (PLAN.md G3, G5).

utm(url, campaign)        adds UTM tags so GA4 can attribute visits from X.
patch_now_thread(text)    turns an Issue's "Patch. Now." list into 1-4 plain
                          tweets for a native thread. X ranks native text well
                          above link posts, and the patch list is the most
                          useful, most shareable part of an Issue.
"""
import re
from urllib.parse import urlencode

LIMIT = 270          # under X's 280 with a margin
MAX_TWEETS = 4


def utm(url, campaign, source="x"):
    sep = "&" if "?" in url else "?"
    return url + sep + urlencode({"utm_source": source, "utm_medium": "social", "utm_campaign": campaign})


def x_len(text):
    """Approximate X's weighted length: most Latin text counts 1 per
    character, wide scripts and emoji count 2."""
    n = sum(2 if ord(ch) > 0x10FF else 1 for ch in text)
    return n + sum(max(0, 23 - len(m.group(0))) for m in BARE_SITE.finditer(text))


# X turns a bare site name such as x.ai into a link, and any link counts as 23 characters
BARE_SITE = re.compile(r"(?<![\w@./:\u2060-])(?:[a-z0-9-]+\.)+(?:com|net|org|io|ai|dev|gov|edu|co|me|app|cloud|uk|de|eu|ca|us)\b(?!\.\w)", re.I)


def _plain(line):
    line = re.sub(r"\s*\((?:\[full story\]|full stories:)[^\n]*?\)\)", "", line)  # links to the Wire mean nothing in a post
    line = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)     # links -> text
    line = re.sub(r"[*_`]+", "", line)                          # bold/italic/code
    return re.sub(r"\s+", " ", line).strip()


def _clip(text, room):
    if x_len(text) <= room:
        return text
    cut = text[: max(0, room - 3)]
    stop = max(cut.rfind(". "), cut.rfind("; "))
    if stop > room * 0.5:
        return cut[: stop + 1]
    return cut[: cut.rfind(" ")].rstrip(",;:") + "..."


def patch_now_bullets(post_text):
    body = post_text.replace("\r\n", "\n")
    m = re.search(r"\n## Patch\. Now\.\n(.*?)(?=\n## |\n\*[^*\n][^\n]*\*\s*\n|\Z)", body, re.S)
    if not m:
        return []
    items, cur = [], None
    for raw in m.group(1).split("\n"):
        s = raw.strip()
        if re.match(r"^(?:[-*]|\d+\.)\s+", s):
            if cur:
                items.append(cur)
            cur = re.sub(r"^(?:[-*]|\d+\.)\s+", "", s)
        elif s and cur is not None:
            cur += " " + s          # wrapped continuation of a list item
    if cur:
        items.append(cur)
    return [_plain(i) for i in items if _plain(i)]


def patch_now_thread(post_text):
    """Return a list of tweet texts (possibly empty). Bullets are packed
    greedily; each tweet carries a 'Patch. Now. (i/n)' header."""
    bullets = patch_now_bullets(post_text)
    if not bullets:
        return []
    header_room = len("Patch. Now. (4/4)\n\n")
    room = LIMIT - header_room
    tweets, cur = [], ""
    dropped = 0
    for b in bullets:
        line = "- " + _clip(b, room - 2)
        if not cur:
            cur = line
        elif x_len(cur + "\n" + line) <= room:
            cur += "\n" + line
        else:
            tweets.append(cur)
            cur = line
        if len(tweets) == MAX_TWEETS:
            break
    if cur and len(tweets) < MAX_TWEETS:
        tweets.append(cur)
    used = sum(t.count("\n- ") + 1 for t in tweets)
    dropped = max(0, len(bullets) - used)
    if dropped:
        more = f"\n(+{dropped} more in the full Issue)"
        if x_len(tweets[-1] + more) <= room:
            tweets[-1] += more
    n = len(tweets)
    return [f"Patch. Now. ({i}/{n})\n\n{t}" for i, t in enumerate(tweets, 1)]


def trim(text, limit):
    """Shorten to whole sentences when enough survives, otherwise to whole words."""
    text = text.strip()
    if len(text) <= limit:
        return text
    cut = text[:limit + 1]
    end = max(cut.rfind(x) for x in (". ", "! ", "? "))
    if end >= limit * 0.5:
        return cut[:end + 1]
    cut = text[: limit - 2].rsplit(" ", 1)[0].rstrip(" ,;:(")
    return cut + "..."


def with_link(words, label, link, tags):
    """One X post: what happened, then the link, then the tags. X counts any link as 23 characters."""
    words = unlinked(words.strip())
    room = 276 - 23 - len(label) - len(tags) - 6  # two blank lines, ": " and the link
    return f"{trim(words, room)}\n\n{label}: {link}\n\n{tags}"


def unlinked(text):
    """X turns ASP.NET into a link to a website; an invisible joiner stops that."""
    return text.replace("ASP.NET", "ASP.\u2060NET")
