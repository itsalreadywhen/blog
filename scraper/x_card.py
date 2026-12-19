"""Light 1200x675 cards for social posts. The card carries a short headline and one
fact; the post text carries the summary, so the two never repeat each other."""
import re
import tempfile
from pathlib import Path

W, H, PAD = 1200, 675, 64
INK, MUTED, WHITE = (23, 25, 28), (84, 90, 100), (255, 255, 255)
# format: (paper, strong colour, label)
KINDS = {"field_note": ((255, 249, 238), (198, 40, 40), "FIELD NOTE"),
         "issue": ((255, 242, 240), (198, 40, 40), "THE WEEKLY ISSUE"),
         "rtfm": ((239, 245, 255), (29, 95, 214), "RTFM"),
         "wire": ((255, 249, 238), (198, 40, 40), "THE WIRE")}
_FONTS = {True: ("LiberationSans-Bold.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"),
          False: ("LiberationSans-Regular.ttf", "arial.ttf", "DejaVuSans.ttf")}


def font(size, bold=True):
    from PIL import ImageFont
    for name in _FONTS[bold]:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    raise RuntimeError("no usable font; install fonts-liberation")


def wrap(d, text, f, width):
    lines, cur = [], ""
    for w in text.split():
        t = f"{cur} {w}".strip()
        if cur and d.textlength(t, font=f) > width:
            lines.append(cur)
            cur = w
        else:
            cur = t
    return lines + [cur]


def fit(d, text, width, height, sizes):
    for size in sizes:
        f = font(size)
        lines = wrap(d, text, f, width)
        if len(lines) * size * 1.12 <= height and all(d.textlength(x, font=f) <= width for x in lines):
            break
    return f, size, lines


def render(kind, headline, date_text="", stat="", stat_label="", bold=False, out_path=None):
    """bold=True puts white type on the strong colour instead of ink on light paper."""
    from PIL import Image, ImageDraw
    paper, strong, label = KINDS[kind]
    bg, ink, quiet, tag_bg, tag_ink = ((strong, WHITE, (255, 226, 222) if strong[0] > 100 else (220, 232, 255), WHITE, strong)
                                       if bold else (paper, INK, MUTED, strong, WHITE))
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    f = font(27)
    tw = d.textlength(label, font=f)
    d.rounded_rectangle([PAD, 54, PAD + tw + 36, 104], 8, fill=tag_bg)
    d.text((PAD + 18, 79), label, font=f, fill=tag_ink, anchor="lm")
    d.text((PAD + tw + 58, 79), date_text, font=font(27, False), fill=quiet, anchor="lm")
    width = W - 2 * PAD
    if stat:  # one big fact in its own panel on the right
        width -= 330
        box = [W - 352, 0, W, H]
        d.rectangle(box, fill=WHITE if bold else strong)
        on = strong if bold else WHITE
        sf, size, _ = fit(d, stat, 290, 200, range(150, 40, -4))
        d.text((W - 176, 310), stat, font=sf, fill=on, anchor="mm")
        lf = font(32)
        for i, line in enumerate(wrap(d, stat_label, lf, 280)):
            d.text((W - 176, 310 + size * 0.5 + 34 + i * 40), line, font=lf, fill=on, anchor="mm")
    hf, size, lines = fit(d, headline, width, 400, range(98, 44, -2))
    y = 138 + (430 - len(lines) * size * 1.12) / 2
    for line in lines:
        d.text((PAD, y), line, font=hf, fill=ink)
        y += size * 1.12
    d.text((PAD, H - 56), "It's Already When.", font=font(30), fill=ink, anchor="lm")
    d.text((PAD + d.textlength("It's Already When.", font=font(30)) + 18, H - 56), "itsalreadywhen.com",
           font=font(27, False), fill=quiet, anchor="lm")
    if out_path is None:
        out_path = tempfile.NamedTemporaryFile(suffix=".png", delete=False).name
    img.save(out_path, "PNG", optimize=True)
    return str(out_path)
