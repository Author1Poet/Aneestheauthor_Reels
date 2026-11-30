"""UNSAID STORIES - Ep5 'Ammi Already Knew' - 2D cinematic short built on the puppet rig."""
import sys, math, random, textwrap, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import rig as R
import actor as A
import scenes as SC
from rig import rsvg

W, H, FPS = 1080, 1920, 30
FD = "/usr/share/fonts/opentype/inter/"
_f = {}
def F(n, s):
    k = (n, int(s))
    if k not in _f: _f[k] = ImageFont.truetype(FD + n, int(s))
    return _f[k]
def sm(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t

# ------------------------------------------------------------------ cast variants
R.CAST["hamza_night"] = dict(R.CAST["hamza"], outfit=(38, 44, 66), sleeve=(38, 44, 66), trim=(26, 30, 46))
R.CAST["hamza_home"] = dict(R.CAST["hamza"], outfit=(206, 194, 164), sleeve=(206, 194, 164), trim=(168, 156, 128), tired=0.08)
R.CAST["hamza_smart"] = dict(R.CAST["hamza"], outfit=(238, 240, 244), sleeve=(238, 240, 244), trim=(34, 44, 74), tired=0.0, circles=0)
for e in list(A.EMOS):
    for m in ("open", "o", "soft"):
        A.EMOS[f"{e}|{m}"] = dict(A.EMOS[e], mouth=m)


class Track:
    def __init__(s, emo="neutral", pose="hold", look="cam"):
        s.cur = dict(emo=emo, pose=pose, look=look, typing=False)
        s.k = [dict(t=0.0, **s.cur)]
        s.rng = random.Random(5)

    def set(s, t, emo=None, pose=None, look=None, typing=None, blend=.3):
        for n, v in (("emo", emo), ("pose", pose), ("look", look), ("typing", typing)):
            if v is not None: s.cur[n] = v
        s.k.append(dict(t=t, blend=blend, **s.cur))

    def talk(s, t0, t1, emo=None, look=None, pose=None):
        s.set(t0, emo, pose, look, blend=.25)
        base = s.cur["emo"]
        t = t0 + .14
        while t < t1 - .12:
            m = s.rng.choice(["open", "open", "o", "soft", ""])
            e = f"{base}|{m}" if m else base
            s.k.append(dict(t=t, blend=.06, flap=True, **dict(s.cur, emo=e)))
            t += s.rng.uniform(.09, .19)
        s.k.append(dict(t=t1, blend=.12, **dict(s.cur, emo=base)))


# ------------------------------------------------------------------ timeline
SHOTS = [("A", 5.5), ("B", 5.5), ("C", 4.5), ("M", 1.8), ("D1", 4.6), ("D2", 3.4), ("D3", 5.4), ("D4", 3.2), ("D5", 7.0),
         ("D6a", 2.4), ("D6b", 3.0), ("L", 1.6), ("E1", 4.2), ("E2", 3.6), ("E3", 3.2), ("E4", 6.6), ("F1", 4.2), ("F2", 3.2),
         ("F3", 3.2), ("G", 6.4), ("END", 3.0)]
T0 = {}
_t = 0.0
for n, d in SHOTS:
    T0[n] = (_t, _t + d); _t += d
TOTAL = _t

def at(shot, off): return T0[shot][0] + off

# dialogue: (speaker, start, end, text)
LINES = [
    ("AMMI", at("D1", .7), at("D1", 3.7), "Hamza, would you like an aaloo paratha?"),
    ("HAMZA", at("D2", .6), at("D2", 2.7), "I lost my job yesterday."),
    ("AMMI", at("D3", 1.2), at("D3", 5.2), "I thought something was wrong. You came home carrying all your things."),
    ("HAMZA", at("D4", .4), at("D4", 2.7), "I didn't know how to tell you."),
    ("AMMI", at("D5", .5), at("D5", 3.1), "You don't have to have the answer today."),
    ("AMMI", at("D5", 3.6), at("D5", 6.8), "Eat first. We'll think about tomorrow together."),
    ("HAMZA", at("E2", .3), at("E2", 2.0), "I'm a quick learner. I won't give up."),
    ("AMMI", at("E2", 2.3), at("E2", 3.5), "Chai. Don't sleep too late."),
    ("AMMI", at("E3", .5), at("E3", 2.9), "You'll do well. Now go."),
    ("INTERVIEWER", at("E4", .5), at("E4", 2.2), "Tell me about yourself."),
    ("HAMZA", at("E4", 2.6), at("E4", 6.0), "I lost my job recently. It taught me what I really want."),
    ("HAMZA", at("F2", .5), at("F2", 2.6), "Ammi! I got the job!"),
    ("AMMI", at("F3", .6), at("F3", 2.8), "See? One day at a time."),
]

# ------------------------------------------------------------------ actors / tracks
def mk(name, seed):
    return dict(name=name, track=Track(), seed=seed)

TR = {k: Track() for k in ("hn", "hh", "hs", "am", "dn")}
TR["hn"] = Track("tired", "hold", "phone"); TR["hh"] = Track("tired", "hold", "away"); TR["hs"] = Track("neutral", "hold", "cam")
TR["am"] = Track("soft", "chest", "cam"); TR["dn"] = Track("neutral", "chest", "cam")

def build_tracks():
    hn, hh, hs, am, dn = (TR[k] for k in ("hn", "hh", "hs", "am", "dn"))
    # --- night
    hn.set(at("A", 1.0), "tired", look="phone", typing=True)
    hn.set(at("A", 3.4), "worry", typing=False)
    hn.set(at("B", 5.0), "sad", look="down")
    hn.set(at("C", 0.0), "sad", look="down", blend=.6)
    hn.set(at("C", 2.4), "hurt", look="far")
    # --- kitchen (Hamza home outfit)
    hh.set(0.0, "tired", look="down")
    hh.set(at("D1", 0.0), "tired", look="down")
    hh.set(at("D1", 3.7), "worry", look="right", blend=.5)
    hh.talk(*LINES[1][1:3], emo="nervous", look="cam")
    hh.set(at("D2", 2.9), "sad", look="down", blend=.5)
    hh.set(at("D3", 0.0), "sad", look="down")
    hh.set(at("D3", 4.9), "hurt", look="down")
    hh.talk(*LINES[3][1:3], emo="hurt", look="down")
    hh.set(at("D4", 2.9), "hurt", look="down")
    hh.set(at("D5", 3.0), "relief", look="up", blend=.6)
    hh.set(at("D5", 5.4), "relief", look="cam")
    hh.set(at("D6a", 0.0), "relief", look="down")
    hh.set(at("D6b", 1.6), "smile", look="down", blend=.5)
    hh.set(at("D6b", 2.4), "smile", look="right")
    # montage
    hh.set(at("E1", 0.0), "neutral", look="phone", typing=True)
    hh.set(at("E1", 3.2), "soft", typing=False)
    hh.talk(*LINES[6][1:3], emo="soft", look="cam")
    hh.set(at("E2", 2.1), "smile", look="right", blend=.4)
    # good news
    hh.set(at("F1", 0.0), "soft", look="down")
    hh.set(at("F1", 1.4), "worry", look="phone", blend=.4)
    hh.set(at("F1", 2.4), "shock", look="phone", blend=.4)
    hh.set(at("F1", 3.5), "smile", look="phone", blend=.5)
    hh.set(at("F2", 0.0), "laugh", look="cam", blend=.5)
    hh.talk(*LINES[11][1:3], emo="laugh", look="cam")
    hh.set(at("F2", 2.7), "laugh", look="right")
    hh.set(at("F3", 0.0), "laugh", look="right")
    hh.set(at("G", 0.0), "smile", look="right", blend=.6)
    hh.set(at("G", 3.2), "laugh", look="right")
    # --- smart outfit
    hs.set(0.0, "nervous", look="cam")
    hs.set(at("E3", 0.0), "nervous", look="right")
    hs.set(at("E3", 2.9), "soft", look="right")
    hs.set(at("E4", 0.0), "nervous", look="left")
    hs.talk(*LINES[10][1:3], emo="soft", look="left")
    hs.set(at("E4", 6.0), "smile", look="left")
    # --- Ammi
    am.set(at("D1", 0.0), "soft", look="down", pose="hold")
    am.talk(*LINES[0][1:3], emo="soft", look="left")
    am.set(at("D1", 3.8), "soft", look="left")
    am.set(at("D2", 0.0), "soft", look="left")
    am.set(at("D3", 0.0), "neutral", look="cam", blend=.5)
    am.talk(*LINES[2][1:3], emo="soft", look="cam")
    am.set(at("D3", 5.2), "soft", look="cam")
    am.set(at("D5", 0.0), "soft", look="cam")
    am.talk(*LINES[4][1:3], emo="soft", look="cam")
    am.set(at("D5", 3.2), "soft", look="down")
    am.talk(*LINES[5][1:3], emo="smile", look="cam")
    am.set(at("D6b", 0.0), "soft", look="left")
    am.set(at("D6b", 1.8), "smile", look="left", blend=.5)
    am.set(at("E3", 0.0), "soft", look="left")
    am.talk(*LINES[8][1:3], emo="smile", look="left")
    am.set(at("E3", 3.0), "smile", look="left")
    am.set(at("F1", 0.0), "soft", look="left")
    am.set(at("F1", 2.4), "shock", look="left", blend=.4)
    am.set(at("F1", 3.5), "smile", look="left")
    am.set(at("F3", 0.0), "smile", look="cam", blend=.5)
    am.talk(*LINES[12][1:3], emo="smile", look="cam")
    am.set(at("F3", 3.0), "laugh", look="cam")
    am.set(at("G", 0.0), "laugh", look="left", blend=.5)
    am.set(at("G", 3.0), "smile", look="left")
    # --- interviewer
    dn.set(at("E4", 0.0), "neutral", look="right")
    dn.talk(*LINES[9][1:3], emo="neutral", look="right")
    dn.set(at("E4", 2.4), "neutral", look="right")
    dn.set(at("E4", 5.4), "smile", look="right", blend=.8)


build_tracks()
ACT = dict(
    hn=A.Actor("hamza_night", TR["hn"].k, seed=3),
    hh=A.Actor("hamza_home", TR["hh"].k, seed=4),
    hs=A.Actor("hamza_smart", TR["hs"].k, seed=5),
    am=A.Actor("ammi", TR["am"].k, seed=6),
    dn=A.Actor("daniyal", TR["dn"].k, seed=7),
)

# ------------------------------------------------------------------ scenes
class Office:
    mood = dict(tint=(1, 1, 1), key=(255, 240, 220), key_dir=-1, key_k=.2)
    vig = .35
    def __init__(s):
        d = SC.lin("wall", [(0, "#e8ecf0", 1), (1, "#c9d0d8", 1)]) + SC.lin("sky", [(0, "#8fc4f0", 1), (1, "#dff0ff", 1)]) + SC.lin("wood", [(0, "#8a5c3a", 1), (1, "#5c3a22", 1)])
        b = ['<rect width="1080" height="960" fill="url(#wall)"/>']
        b.append('<rect x="560" y="80" width="440" height="520" rx="6" fill="url(#sky)"/>')
        rnd = random.Random(3)
        x = 566
        while x < 990:
            w = rnd.uniform(30, 60); h = rnd.uniform(90, 300)
            b.append(f'<rect x="{x:.0f}" y="{600 - h:.0f}" width="{w:.0f}" height="{h:.0f}" fill="#9fb6cc" opacity=".8"/>')
            x += w + 6
        b.append('<rect x="560" y="80" width="440" height="520" rx="6" fill="none" stroke="#f4f6f8" stroke-width="14"/><line x1="780" y1="80" x2="780" y2="600" stroke="#f4f6f8" stroke-width="8"/><line x1="560" y1="340" x2="1000" y2="340" stroke="#f4f6f8" stroke-width="8"/>')
        for i, x0 in enumerate((70, 210)):
            b.append(f'<rect x="{x0}" y="150" width="120" height="150" fill="#fff" stroke="#3a4a5a" stroke-width="8"/><rect x="{x0 + 18}" y="170" width="84" height="8" fill="#b8c0c8"/><rect x="{x0 + 18}" y="190" width="60" height="8" fill="#b8c0c8"/><circle cx="{x0 + 60}" cy="250" r="20" fill="#d8b84a"/>')
        b.append('<rect x="40" y="620" width="1000" height="22" fill="#cfd5db"/>')
        b.append('<ellipse cx="120" cy="610" rx="46" ry="12" fill="#6a4a36"/><path d="M120,600 C70,520 60,470 100,420 C110,470 120,520 120,600 Z M120,600 C150,520 190,480 170,410 C150,460 130,520 120,600Z" fill="#4c8a4c"/>')
        b.append('<rect x="0" y="640" width="1080" height="320" fill="#8e8a84"/>')
        s.static = SC.svg("".join(b), d)
        s.glow = SC.svg('<ellipse cx="780" cy="330" rx="380" ry="300" fill="#fff7e0" opacity=".45" filter="url(#b60)"/>')
    def render(s, t):
        im = s.static.copy(); im.alpha_composite(s.glow); return im

SCN = dict(
    desk=SC.Scene("desk", cx=800, variant="hostel", seed=3),
    kitchen=SC.Scene("kitchen", cx=540, variant="dawn", seed=5),
    office=Office(),
)

GRADE = {  # tint rgb mult, exposure, vignette
    "night": ((.80, .90, 1.14), .92, .55),
    "morning": ((1.08, 1.02, .90), 1.12, .30),
    "bright": ((1.04, 1.02, .98), 1.14, .22),
    "warm": ((1.10, 1.03, .88), 1.10, .34),
}

_vig = {}
def grade(arr, name, boost=0.0):
    tint, ex, v = GRADE[name]
    a = arr.astype(np.float32) * np.array(tint, np.float32) * (ex + boost)
    key = round(v, 2)
    if key not in _vig:
        yy, xx = np.mgrid[0:H, 0:W]
        r = np.hypot((xx - W / 2) / (W / 2), (yy - H * .5) / (H / 2))
        _vig[key] = (1 - v * np.clip(r - .4, 0, 1) ** 1.5).astype(np.float32)[..., None]
    return np.clip(a * _vig[key], 0, 255)

# ------------------------------------------------------------------ props (SVG)
def svgfull(body, w=W, h=H):
    return rsvg(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>'
                '<filter id="b6"><feGaussianBlur stdDeviation="6"/></filter><filter id="b20"><feGaussianBlur stdDeviation="20"/></filter>'
                '<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a6a42"/><stop offset="1" stop-color="#6a4426"/></linearGradient>'
                '<linearGradient id="cb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c79a62"/><stop offset="1" stop-color="#a07444"/></linearGradient>'
                '</defs>' + body + '</svg>', w, h)

def prop_table():
    b = ['<rect x="0" y="1380" width="1080" height="540" fill="url(#wood)"/><rect x="0" y="1380" width="1080" height="10" fill="#c99a6a" opacity=".6"/>']
    for x in range(40, 1080, 180): b.append(f'<line x1="{x}" y1="1390" x2="{x + 40}" y2="1920" stroke="#5a3a22" stroke-width="2" opacity=".25"/>')
    return svgfull("".join(b))

def prop_plate(x, y, rx=150, tt=0.0, paratha=True):
    b = [f'<ellipse cx="{x}" cy="{y + 14}" rx="{rx + 6}" ry="{rx * .30}" fill="#000" opacity=".25" filter="url(#b6)"/>',
         f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx * .32}" fill="#f4efe6"/><ellipse cx="{x}" cy="{y - 2}" rx="{rx * .84}" ry="{rx * .25}" fill="#fff" opacity=".9"/>']
    if paratha:
        b.append(f'<ellipse cx="{x}" cy="{y - 8}" rx="{rx * .66}" ry="{rx * .20}" fill="#d9a24a"/><ellipse cx="{x - 20}" cy="{y - 10}" rx="{rx * .5}" ry="{rx * .14}" fill="#e8b862" opacity=".8"/>')
        for i in range(5):
            b.append(f'<path d="M{x - rx * .5 + i * rx * .25},{y - 18} q10,10 0,24" stroke="#b07a2c" stroke-width="3" fill="none" opacity=".55"/>')
    return "".join(b)

def prop_bowl(x, y, col="#4f8a3a", rx=70):
    return (f'<ellipse cx="{x}" cy="{y + 12}" rx="{rx + 4}" ry="{rx * .3}" fill="#000" opacity=".25" filter="url(#b6)"/>'
            f'<path d="M{x - rx},{y - 16} C{x - rx},{y + 40} {x + rx},{y + 40} {x + rx},{y - 16} Z" fill="#f4efe6"/>'
            f'<ellipse cx="{x}" cy="{y - 16}" rx="{rx}" ry="{rx * .26}" fill="#e4dccd"/><ellipse cx="{x}" cy="{y - 14}" rx="{rx * .82}" ry="{rx * .2}" fill="{col}"/>'
            f'<ellipse cx="{x - 14}" cy="{y - 18}" rx="{rx * .3}" ry="{rx * .06}" fill="#fff" opacity=".35"/>')

def prop_cup(x, y, rx=58):
    return (f'<ellipse cx="{x}" cy="{y + 16}" rx="{rx + 8}" ry="{rx * .28}" fill="#000" opacity=".28" filter="url(#b6)"/>'
            f'<path d="M{x - rx},{y - 70} L{x - rx + 8},{y + 20} C{x - 20},{y + 36} {x + 20},{y + 36} {x + rx - 8},{y + 20} L{x + rx},{y - 70} Z" fill="#f4efe6"/>'
            f'<path d="M{x + rx - 2},{y - 50} C{x + rx + 50},{y - 56} {x + rx + 50},{y + 6} {x + rx - 10},{y + 4}" stroke="#f4efe6" stroke-width="14" fill="none"/>'
            f'<ellipse cx="{x}" cy="{y - 70}" rx="{rx}" ry="{rx * .24}" fill="#e7dccb"/><ellipse cx="{x}" cy="{y - 68}" rx="{rx * .84}" ry="{rx * .18}" fill="#b8793c"/>'
            f'<path d="M{x - rx + 12},{y - 30} C{x - 20},{y - 14} {x + 20},{y - 14} {x + rx - 12},{y - 30}" stroke="#d8613a" stroke-width="6" fill="none" opacity=".6"/>')

def steam(img, x, y, t, n=6, h=190):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(n):
        u = (t * .3 + i / n) % 1.0
        xx = x + math.sin(u * 6 + i * 1.7) * (10 + 18 * u) + (i - n / 2) * 6
        yy = y - u * h; r = 10 + u * 28
        d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=(255, 250, 240, int(80 * math.sin(u * math.pi))))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(9)))

def prop_box_and_id():
    b = []
    # cardboard box
    b.append('<ellipse cx="330" cy="1790" rx="300" ry="40" fill="#000" opacity=".35" filter="url(#b20)"/>')
    b.append('<path d="M60,1560 L560,1560 L600,1790 L20,1790 Z" fill="url(#cb)"/><path d="M60,1560 L100,1500 L520,1500 L560,1560 Z" fill="#b88a54"/>')
    b.append('<rect x="250" y="1640" width="160" height="40" fill="#e8d8b8" opacity=".6"/>')
    # contents
    b.append('<rect x="120" y="1450" width="130" height="100" rx="8" fill="#e7e2d6" transform="rotate(-8 185 1500)"/><rect x="134" y="1466" width="100" height="10" fill="#9a9488" transform="rotate(-8 185 1500)"/>')
    b.append('<path d="M360,1520 C330,1440 380,1380 430,1420 C470,1380 500,1440 470,1520 Z" fill="#4c8a4c"/><rect x="340" y="1510" width="150" height="60" rx="8" fill="#a8432c"/>')
    b.append('<rect x="240" y="1470" width="70" height="90" rx="10" fill="#e8e4de"/><path d="M308,1490 C340,1490 340,1540 308,1540" stroke="#e8e4de" stroke-width="12" fill="none"/>')
    # ID card on lanyard (lying in front)
    b.append('<path d="M640,1700 C760,1600 900,1640 980,1760" stroke="#2f6fd0" stroke-width="16" fill="none" opacity=".95"/>')
    b.append('<g transform="rotate(-9 850 1760)"><rect x="740" y="1680" width="230" height="300" rx="20" fill="#000" opacity=".3" filter="url(#b6)"/>'
             '<rect x="730" y="1660" width="230" height="300" rx="18" fill="#f8f8f4"/><rect x="730" y="1660" width="230" height="64" rx="18" fill="#2f6fd0"/><rect x="730" y="1700" width="230" height="24" fill="#2f6fd0"/>'
             '<text x="845" y="1704" font-family="Inter" font-size="26" font-weight="800" fill="#fff" text-anchor="middle">MERIDIAN TECH</text>'
             '<circle cx="845" cy="1805" r="52" fill="#cfd4da"/><circle cx="845" cy="1790" r="22" fill="#9aa2ac"/><path d="M800,1850 C810,1815 880,1815 890,1850 Z" fill="#9aa2ac"/>'
             '<text x="845" y="1900" font-family="Inter" font-size="30" font-weight="800" fill="#222" text-anchor="middle">HAMZA</text>'
             '<text x="845" y="1930" font-family="Inter" font-size="20" fill="#667" text-anchor="middle">Junior Analyst</text></g>')
    return svgfull("".join(b))

PROPS = {}
def prop(name):
    if name not in PROPS:
        PROPS[name] = dict(table=prop_table, boxid=prop_box_and_id)[name]()
    return PROPS[name]

# ------------------------------------------------------------------ compositing helpers
def bg_layer(scene, t, x0, zoom=2.0, blur=3.0, y0=0):
    im = scene.render(t)
    z = int(round(1080 * zoom)), int(round(960 * zoom))
    big = im.resize(z, Image.BICUBIC)
    x0 = int(max(0, min(z[0] - W, x0))); y0 = int(max(0, min(z[1] - H, y0)))
    out = big.crop((x0, y0, x0 + W, y0 + H))
    if blur: out = out.filter(ImageFilter.GaussianBlur(blur))
    return out

def put_char(frame, key, t, cx, cy, k, glow=None, flip=False):
    c = ACT[key].render(t, hi=True)
    if k != 1.0:
        c = c.resize((int(c.width * k), int(c.height * k)), Image.LANCZOS)
    if flip: c = c.transpose(Image.FLIP_LEFT_RIGHT)
    hx, hy = int(560 * k), int(976 * k)
    if glow:
        a = np.asarray(c, np.float32)
        yy, xx = np.mgrid[0:c.height, 0:c.width]
        g = np.exp(-(((xx - hx) / (230 * k)) ** 2 + ((yy - (hy + 300 * k)) / (260 * k)) ** 2))
        a[..., :3] += np.array(glow, np.float32) * g[..., None] * (a[..., 3:4] / 255)
        c = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    _clip(frame, c, int(cx - hx), int(cy - hy))

def _clip(dst, img, x, y):
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(dst.width, x + img.width), min(dst.height, y + img.height)
    if x1 <= x0 or y1 <= y0: return
    dst.alpha_composite(img.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))

def to_arr(im): return np.asarray(im.convert("RGB"))

def subtitle(img, t):
    """subtitles + speaker labels"""
    cur = None
    for (who, a, b, text) in LINES:
        if a - .05 <= t <= b + .5: cur = (who, a, b, text)
    if not cur: return
    who, a, b, text = cur
    al = min(sm((t - a + .05) / .15), sm((b + .5 - t) / .25))
    d = ImageDraw.Draw(img, "RGBA")
    f = F("Inter-Bold.otf", 54)
    lines = []
    for ln in textwrap.wrap(text, 30):
        lines.append(ln)
    y = 1300 - (len(lines) - 1) * 33
    col = {"AMMI": (255, 214, 120), "HAMZA": (160, 205, 255), "INTERVIEWER": (210, 210, 220)}[who]
    lab = {"AMMI": "AMMI", "HAMZA": "HAMZA", "INTERVIEWER": "INTERVIEWER"}[who]
    fl = F("Inter-SemiBold.otf", 30)
    wl = d.textlength(lab, font=fl) + len(lab) * 4
    x = (W - wl) / 2
    for ch in lab:
        d.text((x, y - 62), ch, font=fl, fill=col + (int(255 * al),), stroke_width=3, stroke_fill=(0, 0, 0, int(200 * al)))
        x += d.textlength(ch, font=fl) + 4
    for i, ln in enumerate(lines):
        d.text((W / 2, y + i * 66), ln, font=f, fill=(255, 255, 255, int(255 * al)), anchor="mt", stroke_width=5, stroke_fill=(0, 0, 0, int(210 * al)))

def caption(img, text, a, b, t, y=330, size=50, italic=False):
    if not (a <= t <= b): return
    al = min(sm((t - a) / .35), sm((b - t) / .35))
    d = ImageDraw.Draw(img, "RGBA")
    f = F("Inter-ExtraBold.otf" if not italic else "Inter-BoldItalic.otf", size)
    for i, ln in enumerate(text.split("\n")):
        d.text((W / 2, y + i * (size * 1.25)), ln, font=f, fill=(255, 255, 255, int(255 * al)), anchor="mt", stroke_width=5, stroke_fill=(0, 0, 0, int(190 * al)))

def hook_text(img, t):
    lines = [[("He", 0), ("rehearsed", 0)], [("one", 1), ("sentence", 1)], [("all", 0), ("night.", 0)]]
    d = ImageDraw.Draw(img, "RGBA")
    f = F("Inter-ExtraBold.otf", 84)
    a0 = .35
    al_all = sm((5.0 - t) / .5) * sm((t - .1) / .2)
    if al_all <= 0: return
    y = 300
    n = 0
    for ln in lines:
        words = [w for w, _ in ln]
        text = " ".join(words)
        tw = d.textlength(text, font=f)
        x = (W - tw) / 2
        for (w, hl) in ln:
            st = a0 + n * .32
            al = sm((t - st) / .25) * al_all
            n += 1
            ww = d.textlength(w + " ", font=f)
            if al > 0:
                if hl:
                    d.rounded_rectangle([x - 10, y + 6, x + d.textlength(w, font=f) + 10, y + 100], 14, fill=(255, 214, 90, int(255 * al)))
                    d.text((x, y), w, font=f, fill=(20, 18, 14, int(255 * al)))
                else:
                    d.text((x, y), w, font=f, fill=(255, 255, 255, int(255 * al)), stroke_width=4, stroke_fill=(0, 0, 0, int(200 * al)))
            x += ww
        y += 108

# ------------------------------------------------------------------ phone detail shot (typing + delete)
def phone_detail(t, lt):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im, "RGBA")
    px, py, pw, ph = 130, 240, 820, 1380
    d.rounded_rectangle([px - 14, py - 14, px + pw + 14, py + ph + 14], 90, fill=(8, 8, 12, 255))
    d.rounded_rectangle([px, py, px + pw, py + ph], 78, fill=(18, 20, 28, 255))
    d.rounded_rectangle([px + pw / 2 - 90, py + 18, px + pw / 2 + 90, py + 58], 20, fill=(0, 0, 0, 255))
    d.text((px + 130, py + 130), "Ammi", font=F("Inter-Bold.otf", 46), fill=(240, 240, 245, 255))
    d.ellipse([px + 40, py + 100, px + 110, py + 170], fill=(150, 70, 90, 255))
    d.text((px + 130, py + 186), "last seen today 9:41 PM", font=F("Inter-Medium.otf", 26), fill=(130, 136, 160, 255))
    d.line([px, py + 240, px + pw, py + 240], fill=(255, 255, 255, 25), width=2)
    # earlier message bubble from Ammi
    d.rounded_rectangle([px + 40, py + 280, px + 520, py + 360], 34, fill=(40, 44, 58, 255))
    d.text((px + 70, py + 304), "Beta, did you eat?", font=F("Inter-Medium.otf", 34), fill=(235, 235, 240, 255))
    full = "Ammi, I need to tell you something."
    # typing 0.8..3.5 ; hold ; delete 5.4..6.4
    if lt < .8: n = 0
    elif lt < 3.4: n = int((lt - .8) / 2.6 * len(full))
    elif lt < 4.1: n = len(full)
    else: n = max(0, int(len(full) * (1 - (lt - 4.1) / .9)))
    txt = full[:n]
    by = py + ph - 150
    d.rounded_rectangle([px + 30, by, px + pw - 110, by + 90], 45, fill=(34, 38, 50, 255))
    if txt:
        d.text((px + 64, by + 24), txt, font=F("Inter-Medium.otf", 36), fill=(240, 240, 248, 255))
        tw = d.textlength(txt, font=F("Inter-Medium.otf", 36))
        if int(lt * 2.2) % 2 == 0: d.rectangle([px + 68 + tw, by + 22, px + 71 + tw, by + 68], fill=(120, 140, 255, 255))
    else:
        d.text((px + 64, by + 24), "Message...", font=F("Inter-Medium.otf", 36), fill=(110, 116, 140, 255))
        if int(lt * 2.2) % 2 == 0: d.rectangle([px + 64, by + 22, px + 67, by + 68], fill=(120, 140, 255, 255))
    # send button
    sx, sy = px + pw - 62, by + 45
    d.ellipse([sx - 44, sy - 44, sx + 44, sy + 44], fill=(100, 90, 240, 255 if n else 110))
    d.polygon([(sx - 14, sy + 14), (sx + 0, sy - 18), (sx + 14, sy + 14), (sx, sy + 6)], fill=(255, 255, 255, 255))
    # thumb hovering over send during 3.6..4.4 (hesitation)
    if 2.9 <= lt <= 4.6:
        u = sm((lt - 2.9) / .6) * sm((4.6 - lt) / .5)
        tx, ty = sx + 30 - 20 * u, sy + 140 - 110 * u + math.sin(lt * 7) * 3 * u
        thumb = Image.new("RGBA", (260, 380), (0, 0, 0, 0)); td = ImageDraw.Draw(thumb)
        td.rounded_rectangle([60, 0, 190, 380], 65, fill=(190, 140, 104, 255))
        td.ellipse([78, 10, 172, 90], fill=(206, 156, 118, 255))
        td.rounded_rectangle([92, 20, 158, 40], 10, fill=(236, 214, 190, 255))
        thumb = thumb.rotate(18, resample=Image.BICUBIC, expand=True)
        sh = Image.new("RGBA", thumb.size, (0, 0, 0, 0))
        sh.putalpha(thumb.getchannel("A").point(lambda v: int(v * .35 * (1 - u * .5))))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)), (int(tx - 80), int(ty - 10)))
        im.alpha_composite(thumb, (int(tx - 100), int(ty - 40)))
    return im

# ------------------------------------------------------------------ montage overlays
def cv_overlay(img, t, lt):
    d = ImageDraw.Draw(img, "RGBA")
    u = sm(lt / .5)
    x = int(lerp(1200, 560, u)); y = 620
    d.rounded_rectangle([x + 12, y + 14, x + 470, y + 650], 22, fill=(0, 0, 0, 90))
    d.rounded_rectangle([x, y, x + 458, y + 636], 20, fill=(252, 252, 250, 255))
    d.rectangle([x, y, x + 458, y + 92], fill=(37, 99, 235, 255))
    d.text((x + 28, y + 24), "HAMZA", font=F("Inter-ExtraBold.otf", 40), fill="white")
    d.text((x + 28, y + 108), "Curriculum Vitae", font=F("Inter-Bold.otf", 28), fill=(40, 48, 70, 255))
    n = int(sm((lt - .6) / 2.0) * 9)
    for i in range(n):
        w = [380, 300, 340, 240, 360, 280, 330, 220, 300][i]
        d.rounded_rectangle([x + 28, y + 168 + i * 48, x + 28 + w, y + 184 + i * 48], 8, fill=(188, 196, 210, 255))
    if lt > 2.6:
        s = sm((lt - 2.6) / .3)
        d.ellipse([x + 458 - 70, y + 636 - 70, x + 458 - 6, y + 636 - 6], fill=(46, 160, 90, int(255 * s)))
        d.line([x + 458 - 54, y + 636 - 38, x + 458 - 42, y + 636 - 26, x + 458 - 22, y + 636 - 50], fill=(255, 255, 255, int(255 * s)), width=8)
    # job cards
    for i, (ttl, sub) in enumerate((("Junior Analyst", "Meridian Tech  -  Applied"), ("Data Associate", "Northwind  -  Applied"), ("Operations Exec", "Pak Logistics  -  Applied"))):
        st = 1.2 + i * .8
        a = sm((lt - st) / .35)
        if a <= 0: continue
        cx0, cy0 = 40, 700 + i * 170 + int((1 - a) * 40)
        d.rounded_rectangle([cx0, cy0, cx0 + 480, cy0 + 140], 24, fill=(24, 28, 40, int(235 * a)))
        d.text((cx0 + 28, cy0 + 28), ttl, font=F("Inter-Bold.otf", 36), fill=(255, 255, 255, int(255 * a)))
        d.text((cx0 + 28, cy0 + 82), sub, font=F("Inter-Medium.otf", 26), fill=(150, 200, 255, int(255 * a)))

def call_overlay(img, t, lt):
    d = ImageDraw.Draw(img, "RGBA")
    if lt < 1.5:  # incoming call card (slides down)
        u = sm(lt / .3)
        y = int(lerp(-260, 150, u));
        d.rounded_rectangle([60, y, 1020, y + 220], 40, fill=(20, 22, 30, 245))
        d.ellipse([90, y + 40, 230, y + 180], fill=(37, 99, 235, 255))
        d.text((160, y + 110), "M", font=F("Inter-ExtraBold.otf", 70), fill="white", anchor="mm")
        d.text((260, y + 52), "Meridian Tech HR", font=F("Inter-Bold.otf", 44), fill="white")
        d.text((260, y + 112), "incoming call...", font=F("Inter-Medium.otf", 32), fill=(150, 156, 180, 255))
        d.ellipse([880, y + 60, 960, y + 140], fill=(52, 199, 89, 255))
    elif 1.6 <= lt <= 3.3:
        u = sm((lt - 1.6) / .3) * sm((3.3 - lt) / .25)
        y = int(lerp(-260, 150, u))
        d.rounded_rectangle([60, y, 1020, y + 330], 40, fill=(20, 22, 30, 245))
        d.text((100, y + 34), "Meridian Tech HR", font=F("Inter-Bold.otf", 38), fill=(150, 200, 255, 255))
        d.text((100, y + 100), "Congratulations, Hamza!", font=F("Inter-ExtraBold.otf", 54), fill="white")
        d.text((100, y + 176), "You have been selected for the\nposition of Junior Analyst.", font=F("Inter-Medium.otf", 36), fill=(225, 228, 238, 255), spacing=8)

# ------------------------------------------------------------------ frame
def lower_table(img, t, items):
    img.alpha_composite(prop("table"))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ov2 = svgfull("".join(items))
    img.alpha_composite(ov2)

def kitchen_items(t, slide=None, plate=True):
    items = []
    if plate:
        items.append(prop_plate(300, 1560, 150))
    items.append(prop_cup(860, 1600))
    cx = 700
    if slide is not None:
        cx = lerp(1000, 520, slide)
    items.append(prop_bowl(cx, 1640, "#4f8a3a", 76))
    return items

def frame(t):
    sh = next(n for n, _ in SHOTS if T0[n][0] <= t < T0[n][1]) if t < TOTAL else "END"
    a, b = T0[sh]
    lt = t - a
    img = None
    gname = "night"; boost = 0.0
    tail = None
    if sh in ("A", "B", "C"):
        gname = "night"
        if sh == "A":
            z = 1.0 + .06 * (lt / 5.5)
            img = bg_layer(SCN["desk"], t, 2 * 800 - 540, 2.0, 5.5)
            put_char(img, "hn", t, 540, 960 + 20, 1.12 * z, glow=(40, 66, 130))
        elif sh == "B":
            img = bg_layer(SCN["desk"], t, 2 * 800 - 540, 2.0, 14)
            img = Image.fromarray(np.clip(to_arr(img) * .35, 0, 255).astype(np.uint8)).convert("RGBA")
            img.alpha_composite(phone_detail(t, lt))
        else:
            img = bg_layer(SCN["desk"], t, 2 * 800 - 640, 1.8, 3.5)
            put_char(img, "hn", t, 560, 800, .80)
            img.alpha_composite(prop("boxid"))
    elif sh in ("M", "L"):
        img = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        gname = "morning"
    else:
        # all remaining shots: scene shots
        gname = "morning"
        if sh in ("D1", "D6b", "E3", "F1", "G"):  # kitchen two-shot
            img = bg_layer(SCN["kitchen"], t, 820, 2.0, 2.2)
            lowhh = "hs" if sh == "E3" else "hh"
            put_char(img, "am", t, 800, 940, .82)
            put_char(img, lowhh, t, 280, 1010, .82)
            sl = None
            if sh == "D6b":
                sl = 1.0
            lower_table(img, t, kitchen_items(t, sl, plate=True))
            steam(img, 860, 1530, t)
            if sh == "G": gname = "warm"
            if sh == "F1": call_overlay(img, t, lt)
        elif sh in ("D2", "D4", "F2"):
            img = bg_layer(SCN["kitchen"], t, 60, 2.0, 5.0)
            put_char(img, "hh", t, 540, 960 + 10, 1.14 + .03 * lt / 3.0)
            if sh == "F2": gname = "bright"
        elif sh in ("D3", "D5", "F3"):
            img = bg_layer(SCN["kitchen"], t, 820 - 120, 2.0, 5.0)
            put_char(img, "am", t, 540, 970, 1.14 + .03 * lt / 5.0)
            if sh == "F3": gname = "bright"
        elif sh == "D6a":
            img = bg_layer(SCN["kitchen"], t, 400, 2.0, 12)
            s = sm(lt / 1.6)
            img.alpha_composite(svgfull(prop_plate(480, 1200, 260) + prop_bowl(lerp(1000, 640, s), 1360, "#4f8a3a", 130) + prop_cup(900, 1240, 90)))
            steam(img, 900, 1090, t)
        elif sh == "L":
            img = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        elif sh in ("E1", "E2"):
            gname = "warm"
            img = bg_layer(SCN["desk"], t, 2 * 800 - 540, 2.0, 5.0)
            put_char(img, "hh", t, 540, 980, 1.05)
            if sh == "E1":
                cv_overlay(img, t, lt)
                caption(img, "Updating the CV...", a + .2, a + 1.9, t, 250)
                caption(img, "Applying everywhere...", a + 2.1, a + 4.0, t, 250)
            else:
                steam_x = 880
                u = sm((lt - 1.9) / .7)
                if lt > 1.9:
                    img.alpha_composite(svgfull(prop_cup(lerp(1300, 860, u), 1600, 74)))
                    if u > .6: steam(img, 860, 1480, t)
                caption(img, "Practising for the interview...", a + .2, a + 1.8, t, 250)
        elif sh == "E4":
            gname = "bright"
            img = bg_layer(SCN["office"], t, 380, 2.0, 3.0)
            put_char(img, "dn", t, 280, 1010, .78)
            put_char(img, "hs", t, 800, 1010, .82)
            deskb = svgfull('<rect x="0" y="1400" width="1080" height="520" fill="#7c5a3c"/><rect x="0" y="1400" width="1080" height="12" fill="#b88a5a"/>'
                            '<rect x="90" y="1450" width="260" height="170" rx="10" fill="#f4f6f8"/><rect x="104" y="1464" width="232" height="140" fill="#e1e6ee"/>'
                            '<rect x="640" y="1470" width="180" height="140" rx="8" fill="#fff"/><rect x="660" y="1494" width="130" height="10" fill="#aab"/><rect x="660" y="1516" width="100" height="10" fill="#aab"/>'
                            '<ellipse cx="920" cy="1500" rx="70" ry="14" fill="#000" opacity=".2"/><path d="M880,1500 L890,1440 L950,1440 L960,1500 Z" fill="#2f6fd0"/>')
            img.alpha_composite(deskb)
            if lt < 2.0: caption(img, "The interview", a + .1, a + 1.8, t, 250)
        elif sh == "END":
            img = bg_layer(SCN["kitchen"], t, 820, 2.0, 2.2)
            gname = "warm"
    arr = grade(to_arr(img), gname, boost)
    img = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    # post per-shot overlays (text drawn after grading)
    if sh == "A": hook_text(img, lt)
    if sh == "C": caption(img, "Yesterday, Hamza lost his job.", a + .3, a + 4.0, t, 250, 54)
    if sh == "M":
        d = ImageDraw.Draw(img, "RGBA")
        al = min(sm(lt / .4), sm((1.8 - lt) / .35))
        d.text((W / 2, H / 2), "The next morning", font=F("Inter-ExtraBold.otf", 84), fill=(255, 255, 255, int(255 * al)), anchor="mm")
    if sh == "L":
        d = ImageDraw.Draw(img, "RGBA")
        al = min(sm(lt / .3), sm((1.6 - lt) / .3))
        d.text((W / 2, H / 2), "A few days later", font=F("Inter-ExtraBold.otf", 84), fill=(255, 255, 255, int(255 * al)), anchor="mm")
    subtitle(img, t)
    # fades
    fade = 1.0
    if sh == "C" and lt > 3.8: fade = sm((4.5 - lt) / .7)
    if sh == "D1" and lt < .6: fade = sm(lt / .6)
    if sh == "A" and lt < .5: fade = sm(lt / .5)
    if sh == "G" and lt > 4.0:
        fade = 1 - .55 * sm((lt - 4.0) / 1.2)
    if sh == "END":
        fade = .45 - .45 * sm(lt / 1.0) + 0.0
    if fade < 1.0:
        a_ = np.asarray(img.convert("RGB"), np.float32) * fade
        img = Image.fromarray(a_.astype(np.uint8)).convert("RGBA")
    if sh == "G" and lt > 4.0 or sh == "END":
        pass
    if (sh == "G" and lt > 4.2) or sh == "END":
        d = ImageDraw.Draw(img, "RGBA")
        base = T0["G"][0] + 4.2
        if sh == "END": al1 = 1.0 * sm((T0["END"][1] - t) / .6)
        else: al1 = sm((t - base) / .6)
        for i, ln in enumerate(["Sometimes, the end", "of one chapter is the", "beginning of", "something better."]):
            d.text((W / 2, 700 + i * 96), ln, font=F("Inter-BoldItalic.otf", 74), fill=(255, 255, 255, int(255 * al1)), anchor="mm")
        if sh == "END":
            al2 = sm((t - T0["END"][0] - .5) / .6) * sm((T0["END"][1] - t) / .5)
            for j, ch in enumerate("UNSAID STORIES"):
                pass
            txt = "U N S A I D   S T O R I E S"
            d.text((W / 2, 1130), txt, font=F("Inter-ExtraBold.otf", 50), fill=(255, 214, 90, int(255 * al2)), anchor="mm")
    return img.convert("RGB")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "info":
        print("TOTAL", TOTAL, int(TOTAL * FPS))
        for n, (a, b) in T0.items(): print(n, round(a, 2), round(b, 2))
    elif cmd == "sheet":
        out = sys.argv[2]; ts = [float(x) for x in sys.argv[3:]]
        w = 270; sh = Image.new("RGB", (w * len(ts), 480))
        for i, t in enumerate(ts):
            sh.paste(frame(t).resize((w, 480)), (i * w, 0))
        sh.save(out)
    elif cmd == "frame":
        frame(float(sys.argv[3])).save(sys.argv[2])
    elif cmd == "render":
        import subprocess
        out, f0, f1 = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + ".tmp.mp4"], stdin=subprocess.PIPE)
        for i in range(f0, f1):
            p.stdin.write(np.asarray(frame(i / FPS)).tobytes())
        p.stdin.close(); p.wait()
        import os; os.rename(out + ".tmp.mp4", out)
