"""UNSAID STORIES - Ep5 v2 (revision): more cinematic coverage, readable phone UI, full job-search / interview / offer sequence."""
import sys, math, random, textwrap
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import film as FL
from film import F, sm, lerp, Track, svgfull, prop_plate, prop_bowl, prop_cup, steam, prop, bg_layer, _clip, to_arr, GRADE, SCN
import actor as A

W, H, FPS = 1080, 1920, 30
GRADE.update(morning=((1.04, 1.0, .92), 1.0, .30), bright=((1.02, 1.02, 1.0), 1.0, .22), warm=((1.07, 1.02, .91), 1.02, .34))

SHOTS = [("A", 4.2), ("B", 5.2), ("C", 3.0),
         ("K1", 3.6), ("K2", 3.0), ("K3", 4.6), ("K4", 2.8), ("K5", 5.6), ("K6", 1.8), ("K7", 2.0),
         ("J1", 2.6), ("J2", 3.4), ("J3", 3.4), ("J4", 3.4),
         ("I1", 2.0), ("I2", 4.4), ("I3", 5.6), ("I4", 2.0), ("I5", 1.2),
         ("P1", 1.8), ("P2", 4.0), ("P3", 3.6), ("H", 2.4), ("O4", 3.2), ("O5", 2.6),
         ("Z", 4.6), ("END", 2.4)]
T0 = {}
_t = 0.0
for n, d in SHOTS:
    T0[n] = (_t, _t + d); _t += d
TOTAL = _t
def at(s, o): return T0[s][0] + o

LINES = [
    ("AMMI", at("K1", .5), at("K1", 3.4), "Hamza, would you like an aaloo paratha?"),
    ("HAMZA", at("K2", .5), at("K2", 2.5), "I lost my job yesterday."),
    ("AMMI", at("K3", .3), at("K3", 4.4), "I thought something was wrong. You came home carrying all your things."),
    ("HAMZA", at("K4", .3), at("K4", 2.5), "I didn't know how to tell you."),
    ("AMMI", at("K5", .3), at("K5", 2.8), "You don't have to have the answer today."),
    ("AMMI", at("K5", 2.95), at("K5", 5.5), "Eat first. We'll think about tomorrow together."),
    ("HAMZA", at("J3", .2), at("J3", 2.1), "I'm a quick learner. I won't give up."),
    ("AMMI", at("J3", 2.1), at("J3", 3.3), "Chai. Don't sleep late."),
    ("AMMI", at("J4", .4), at("J4", 2.3), "You'll do well. Now go."),
    ("INTERVIEWER", at("I2", .3), at("I2", 3.0), "Good morning, Hamza. Please, have a seat."),
    ("HAMZA", at("I2", 3.2), at("I2", 4.2), "Thank you."),
    ("INTERVIEWER", at("I3", .2), at("I3", 1.8), "Tell me about yourself."),
    ("HAMZA", at("I3", 2.0), at("I3", 5.3), "I lost my job recently. It showed me what I want."),
    ("INTERVIEWER", at("I4", .2), at("I4", 1.8), "That's honest. I like that."),
    ("HAMZA", at("O4", .3), at("O4", 2.2), "Ammi! I got the job!"),
    ("AMMI", at("O5", .5), at("O5", 2.4), "See? One day at a time."),
]

# ------------------------------------------------------------------ tracks
TR = dict(hn=Track("tired", "hold", "phone"), hh=Track("tired", "hold", "down"), hs=Track("neutral", "chest", "cam"),
          am=Track("soft", "chest", "left"), dn=Track("neutral", "chest", "right"))
def tk():
    hn, hh, hs, am, dn = (TR[k] for k in ("hn", "hh", "hs", "am", "dn"))
    L = LINES
    # ---------- Hamza night
    hn.set(at("A", 1.0), "tired", look="phone", typing=True)
    hn.set(at("A", 3.2), "worry", typing=False)
    hn.set(at("B", 5.0), "sad", look="down")
    hn.set(at("C", .0), "sad", look="down", blend=.6)
    hn.set(at("C", 2.2), "hurt", look="far")
    # ---------- Hamza kitchen
    hh.set(at("K1", 0), "tired", look="down", pose="chest")
    hh.set(at("K1", 3.7), "worry", look="right", blend=.5)
    hh.set(at("K2", 0), "worry", look="right")
    hh.talk(L[1][1], L[1][2], emo="nervous", look="right")
    hh.set(at("K2", 2.6), "sad", look="down", blend=.5)
    hh.set(at("K3", 0), "sad", look="down")
    hh.set(at("K3", 4.4), "hurt", look="down")
    hh.set(at("K4", 0), "hurt", look="down")
    hh.talk(L[3][1], L[3][2], emo="hurt", look="down")
    hh.set(at("K4", 2.6), "hurt", look="down")
    hh.set(at("K5", 3.2), "relief", look="up", blend=.6)
    hh.set(at("K5", 4.8), "relief", look="right")
    hh.set(at("K6", 0), "relief", look="down")
    hh.set(at("K7", 0), "relief", look="right", blend=.5)
    hh.set(at("K7", 1.0), "smile", look="right", blend=.5)
    # ---------- job search (home outfit)
    hh.set(at("J1", 0), "neutral", look="down", typing=True, pose="hold")
    hh.set(at("J3", 0), "soft", look="cam", typing=False, pose="chest")
    hh.talk(L[6][1], L[6][2], emo="soft", look="cam")
    hh.set(at("J3", 2.2), "smile", look="right", blend=.4)
    # ---------- offer (home outfit)
    # ---------- Hamza smart
    hs.set(at("J4", 0), "nervous", look="left")
    hs.set(at("J4", 2.3), "soft", look="left", blend=.5)
    hs.set(at("I1", 0), "nervous", look="left")
    hs.set(at("I2", 0), "nervous", look="left")
    hs.set(at("I2", 2.9), "nervous", look="left")
    hs.talk(L[10][1], L[10][2], emo="soft", look="left")
    hs.set(at("I3", 0), "nervous", look="left")
    hs.talk(L[12][1], L[12][2], emo="soft", look="left")
    hs.set(at("I3", 5.7), "soft", look="left", blend=.6)
    hs.set(at("I4", 0), "soft", look="left")
    hs.set(at("I5", 0), "smile", look="left", blend=.7)
    # --- after the interview: the offer
    hs.set(at("P1", 0), "soft", look="far", pose="hold")
    hs.set(at("P1", 1.1), "soft", look="phone", blend=.4)
    hs.set(at("P2", 0), "worry", look="phone")
    hs.set(at("P3", 0), "worry", look="phone")
    hs.set(at("P3", .5), "shock", look="phone", blend=.3)
    hs.set(at("P3", 1.2), "shock", look="phone", pose="mouth", blend=.4)
    hs.set(at("P3", 1.9), "relief", look="phone", pose="hold", blend=.5)
    hs.set(at("P3", 2.4), "smile", look="up", blend=.5)
    hs.set(at("P3", 3.0), "laugh", look="up", blend=.4)
    hs.set(at("H", 0), "smile", look="right", pose="chest", blend=.5)
    hs.set(at("O4", 0), "laugh", look="right")
    hs.talk(L[14][1], L[14][2], emo="laugh", look="right")
    hs.set(at("O4", 2.4), "laugh", look="right")
    hs.set(at("Z", 0), "smile", look="right", blend=.6)
    hs.set(at("Z", 2.4), "laugh", look="right", blend=.5)
    hs.set(at("Z", 3.4), "smile", look="right", blend=.8)
    # ---------- Ammi
    am.set(at("K1", 0), "soft", look="down")
    am.talk(L[0][1], L[0][2], emo="soft", look="left")
    am.set(at("K1", 3.7), "soft", look="left")
    am.set(at("K3", 0), "neutral", look="left", blend=.5)
    am.talk(L[2][1], L[2][2], emo="soft", look="left")
    am.set(at("K3", 4.6), "soft", look="left", blend=.5)
    am.set(at("K5", 0), "soft", look="left")
    am.talk(L[4][1], L[4][2], emo="soft", look="left")
    am.set(at("K5", 2.85), "soft", look="down")
    am.talk(L[5][1], L[5][2], emo="smile", look="left")
    am.set(at("K6", 0), "smile", look="left")
    am.set(at("K7", .6), "smile", look="left", blend=.6)
    am.set(at("J3", 0), "soft", look="left")
    am.talk(L[7][1], L[7][2], emo="soft", look="left")
    am.set(at("J4", 0), "soft", look="left")
    am.talk(L[8][1], L[8][2], emo="smile", look="left")
    am.set(at("J4", 2.4), "smile", look="left")
    am.set(at("H", 0), "soft", look="down")
    am.set(at("H", 1.4), "soft", look="left", blend=.5)
    am.set(at("O4", 0), "soft", look="left")
    am.set(at("O4", 1.4), "shock", look="left", blend=.3)
    am.set(at("O4", 2.1), "smile", look="left", blend=.4)
    am.set(at("O5", 0), "smile", look="left", blend=.4)
    am.talk(L[15][1], L[15][2], emo="smile", look="left")
    am.set(at("O5", 2.5), "laugh", look="left", blend=.4)
    am.set(at("Z", 0), "laugh", look="left", blend=.5)
    am.set(at("Z", 2.4), "smile", look="left", blend=.7)
    # ---------- interviewer
    dn.set(at("I1", 0), "neutral", look="right")
    dn.set(at("I2", 0), "soft", look="right")
    dn.talk(L[9][1], L[9][2], emo="soft", look="right")
    dn.set(at("I3", 0), "neutral", look="right")
    dn.talk(L[11][1], L[11][2], emo="neutral", look="right")
    dn.set(at("I3", 2.0), "neutral", look="right")
    dn.set(at("I3", 4.8), "soft", look="right", blend=.8)
    dn.set(at("I4", 0), "soft", look="right")
    dn.talk(L[13][1], L[13][2], emo="smile", look="right")
    dn.set(at("I4", 1.9), "smile", look="right")
tk()
ACT = dict(hn=A.Actor("hamza_night", TR["hn"].k, seed=3), hh=A.Actor("hamza_home", TR["hh"].k, seed=4),
           hs=A.Actor("hamza_smart", TR["hs"].k, seed=5), am=A.Actor("ammi", TR["am"].k, seed=6), dn=A.Actor("daniyal", TR["dn"].k, seed=7))

class Street:
    mood = dict(tint=(1, 1, 1), key=(255, 240, 220), key_dir=-1, key_k=.2)
    vig = .3
    def __init__(s, label="MERIDIAN TECH"):
        import scenes as SC2
        d = SC2.lin("sky", [(0, "#79b6ee", 1), (1, "#dcefff", 1)]) + SC2.lin("glass", [(0, "#6f95b8", 1), (1, "#3f5f82", 1)])
        b = ['<rect width="1080" height="960" fill="url(#sky)"/>']
        rnd = random.Random(8)
        x = 520
        while x < 1080:
            w = rnd.uniform(60, 120); h = rnd.uniform(220, 420)
            b.append(f'<rect x="{x:.0f}" y="{640 - h:.0f}" width="{w:.0f}" height="{h:.0f}" fill="#a9bdd0"/>')
            x += w + 10
        b.append('<rect x="-20" y="60" width="520" height="590" fill="url(#glass)"/>')
        for r in range(10):
            for c in range(6):
                b.append(f'<rect x="{10 + c * 82}" y="{90 + r * 54}" width="72" height="44" fill="#9fc4e8" opacity="{.55 + .3 * ((r + c) % 2)}"/>')
        b.append(f'<rect x="60" y="500" width="380" height="64" rx="8" fill="#10233a"/><text x="250" y="545" font-family="Inter" font-size="40" font-weight="800" fill="#fff" text-anchor="middle">{label}</text>')
        b.append('<rect x="0" y="640" width="1080" height="320" fill="#b8b4ac"/><rect x="0" y="640" width="1080" height="14" fill="#d6d2c8"/>')
        b.append('<rect x="820" y="470" width="14" height="190" fill="#4a3a2a"/><circle cx="827" cy="430" r="110" fill="#5a9a52"/><circle cx="760" cy="470" r="70" fill="#4c8a46"/><circle cx="900" cy="470" r="76" fill="#4c8a46"/>')
        s.static = SC2.svg("".join(b), d)
        s.glow = SC2.svg('<ellipse cx="700" cy="120" rx="420" ry="220" fill="#fff6d8" opacity=".5" filter="url(#b60)"/>')
    def render(s, t):
        im = s.static.copy(); im.alpha_composite(s.glow); return im
SCN["street"] = Street()

# ------------------------------------------------------------------ cinematic helpers
def key_light(c, side, col, k=.22):
    a = np.asarray(c, np.float32).copy()
    xs = np.linspace(0, 1, a.shape[1], dtype=np.float32)[None, :, None]
    g = (xs if side > 0 else 1 - xs) ** 1.8
    a[..., :3] += np.array(col, np.float32) * g * k * (a[..., 3:4] / 255)
    a[..., :3] *= (1 - .10 * (1 - g))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")

WHO = dict(hn="HAMZA", hh="HAMZA", hs="HAMZA", am="AMMI", dn="INTERVIEWER")
def speaking(key, t):
    return any(w == WHO[key] and a - .05 <= t <= b for (w, a, b, _) in LINES)

def put(frame, key, t, cx, cy, k, side=-1, col=(255, 196, 130), glow=None, shadow=True, kl=.22):
    if speaking(key, t):   # small emphatic nods while speaking
        cy += 4 * math.sin(t * 6.1) * k + 2; cx += 2.5 * math.sin(t * 3.7)
    else:                  # breathing sway while listening
        cy += 2 * math.sin(t * 1.5); cx += 1.5 * math.sin(t * .8 + 1)
    c = ACT[key].render(t, hi=True)
    if k != 1.0:
        c = c.resize((int(c.width * k), int(c.height * k)), Image.LANCZOS)
    c = key_light(c, side, col, kl)
    if glow:
        a = np.asarray(c, np.float32)
        hx, hy = int(560 * k), int(976 * k)
        yy, xx = np.mgrid[0:c.height, 0:c.width]
        g = np.exp(-(((xx - hx) / (230 * k)) ** 2 + ((yy - (hy + 300 * k)) / (260 * k)) ** 2))
        a[..., :3] += np.array(glow, np.float32) * g[..., None] * (a[..., 3:4] / 255)
        c = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    hx, hy = int(560 * k), int(976 * k)
    x, y = int(cx - hx), int(cy - hy)
    if shadow:
        sh = Image.new("RGBA", c.size, (10, 6, 12, 0))
        sh.putalpha(c.getchannel("A").point(lambda v: int(v * .30)))
        sh = sh.filter(ImageFilter.GaussianBlur(22))
        _clip(frame, sh, x + int(16 * k), y + int(22 * k))
    _clip(frame, c, x, y)

def silhouette(frame, key, t, cx, cy, k, blur=10, shade=(16, 12, 18)):
    c = ACT[key].render(t, hi=True)
    c = c.resize((int(c.width * k), int(c.height * k)), Image.LANCZOS)
    a = c.getchannel("A")
    s = Image.new("RGBA", c.size, shade + (0,))
    s.putalpha(a.point(lambda v: int(v * .96)))
    s = s.filter(ImageFilter.GaussianBlur(blur))
    hx, hy = int(560 * k), int(976 * k)
    _clip(frame, s, int(cx - hx), int(cy - hy))

def rays(img, x0, zoom=2.0, a=.16):
    """warm light shafts from the kitchen window (scene x 70-370, y 100-460)"""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    wx = lambda x: x * zoom - x0
    for i, (xa, xb) in enumerate(((70, 150), (170, 250), (270, 350))):
        pts = [(wx(xa), 200 * zoom), (wx(xb), 200 * zoom), (wx(xb) + 700, 1500), (wx(xa) + 560, 1500)]
        d.polygon(pts, fill=(255, 226, 170, int(255 * a * .5 * (.7 + .3 * (i % 2)))))
    lay = lay.filter(ImageFilter.GaussianBlur(40))
    arr = np.asarray(lay, np.float32)
    ys = np.linspace(1, .2, H, dtype=np.float32)[:, None]
    arr[..., 3] *= ys
    img.alpha_composite(Image.fromarray(arr.astype(np.uint8), "RGBA"))

def finish(img, grade_name, t, push=0.0, grain=3.5, bloom=.06):
    arr = FL.grade(np.asarray(img.convert("RGB")), grade_name)
    if bloom:
        small = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).resize((W // 6, H // 6), Image.BILINEAR)
        hi = np.asarray(small, np.float32)
        hi = np.clip(hi - 170, 0, 255) * 1.6
        bl = Image.fromarray(np.clip(hi, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BICUBIC)
        arr = np.clip(arr + np.asarray(bl, np.float32) * bloom * 3, 0, 255)
    if grain:
        rng = np.random.default_rng(int(t * 30) % 997)
        arr = arr + rng.normal(0, grain, (H // 2, W // 2, 1)).astype(np.float32).repeat(2, 0).repeat(2, 1)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")

def push_zoom(img, z, px=540, py=960):
    if z <= 1.0001: return img
    w, h = img.size
    nw, nh = w / z, h / z
    x0 = min(max(px - nw * (px / w), 0), w - nw); y0 = min(max(py - nh * (py / h), 0), h - nh)
    return img.resize((w, h), Image.BICUBIC, box=(x0, y0, x0 + nw, y0 + nh))

# ------------------------------------------------------------------ text layers
def subtitle(img, t):
    cur = None
    for (who, a, b, text) in LINES:
        if a - .05 <= t <= b + .5: cur = (who, a, b, text)
    if not cur: return
    who, a, b, text = cur
    al = min(sm((t - a + .05) / .15), sm((b + .5 - t) / .25))
    d = ImageDraw.Draw(img, "RGBA")
    f = F("Inter-Bold.otf", 58)
    lines = textwrap.wrap(text, 27)
    y = 1330 - (len(lines) - 1) * 36
    col = {"AMMI": (255, 214, 120), "HAMZA": (160, 205, 255), "INTERVIEWER": (225, 225, 235)}[who]
    fl = F("Inter-SemiBold.otf", 32)
    lab = who
    wl = d.textlength(lab, font=fl) + len(lab) * 4
    x = (W - wl) / 2
    for ch in lab:
        d.text((x, y - 68), ch, font=fl, fill=col + (int(255 * al),), stroke_width=3, stroke_fill=(0, 0, 0, int(200 * al)))
        x += d.textlength(ch, font=fl) + 4
    for i, ln in enumerate(lines):
        d.text((W / 2, y + i * 72), ln, font=f, fill=(255, 255, 255, int(255 * al)), anchor="mt", stroke_width=6, stroke_fill=(0, 0, 0, int(215 * al)))

def caption(img, text, a, b, t, y=250, size=54):
    FL.caption(img, text, a, b, t, y, size)

def title_card(img, text, lt, dur):
    d = ImageDraw.Draw(img, "RGBA")
    al = min(sm(lt / .3), sm((dur - lt) / .3))
    d.text((W / 2, H / 2), text, font=F("Inter-ExtraBold.otf", 86), fill=(255, 255, 255, int(255 * al)), anchor="mm")

# ------------------------------------------------------------------ screens
def phone_screen(t, lt, mode):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im, "RGBA")
    px, py, pw, ph = 50, 170, 980, 1500
    d.rounded_rectangle([px - 16, py - 16, px + pw + 16, py + ph + 16], 100, fill=(6, 6, 10, 255))
    d.rounded_rectangle([px, py, px + pw, py + ph], 86, fill=(18, 20, 28, 255))
    d.rounded_rectangle([px + pw / 2 - 100, py + 20, px + pw / 2 + 100, py + 66], 23, fill=(0, 0, 0, 255))
    if mode == "type":
        d.ellipse([px + 46, py + 112, px + 134, py + 200], fill=(150, 70, 90, 255))
        d.text((px + 160, py + 120), "Ammi", font=F("Inter-Bold.otf", 56), fill=(240, 240, 245, 255))
        d.text((px + 160, py + 192), "online", font=F("Inter-Medium.otf", 32), fill=(110, 200, 140, 255))
        d.line([px, py + 262, px + pw, py + 262], fill=(255, 255, 255, 28), width=2)
        d.rounded_rectangle([px + 44, py + 310, px + 660, py + 410], 40, fill=(40, 44, 58, 255))
        d.text((px + 78, py + 336), "Beta, did you eat?", font=F("Inter-Medium.otf", 42), fill=(235, 235, 240, 255))
        full = "Ammi, I need to tell you something."
        if lt < .8: n = 0
        elif lt < 3.2: n = int((lt - .8) / 2.4 * len(full))
        elif lt < 4.2: n = len(full)
        else: n = max(0, int(len(full) * (1 - (lt - 4.2) / .9)))
        txt = full[:n]
        by = py + ph - 200
        ft = F("Inter-Medium.otf", 44)
        d.rounded_rectangle([px + 34, by, px + pw - 130, by + 116], 58, fill=(34, 38, 50, 255))
        if txt:
            d.text((px + 70, by + 34), txt, font=ft, fill=(245, 245, 252, 255))
            tw = d.textlength(txt, font=ft)
            if int(lt * 2.2) % 2 == 0: d.rectangle([px + 74 + tw, by + 30, px + 77 + tw, by + 86], fill=(130, 150, 255, 255))
        else:
            d.text((px + 70, by + 34), "Message...", font=ft, fill=(110, 116, 140, 255))
            if int(lt * 2.2) % 2 == 0: d.rectangle([px + 70, by + 30, px + 73, by + 86], fill=(130, 150, 255, 255))
        sx, sy = px + pw - 70, by + 58
        d.ellipse([sx - 52, sy - 52, sx + 52, sy + 52], fill=(100, 90, 240, 255 if n else 110))
        d.polygon([(sx - 17, sy + 16), (sx, sy - 22), (sx + 17, sy + 16), (sx, sy + 7)], fill=(255, 255, 255, 255))
        if 2.8 <= lt <= 4.7:
            u = sm((lt - 2.8) / .6) * sm((4.7 - lt) / .5)
            tx, ty = sx + 36 - 24 * u, sy + 170 - 130 * u + math.sin(lt * 7) * 3 * u
            thumb = Image.new("RGBA", (300, 440), (0, 0, 0, 0)); td = ImageDraw.Draw(thumb)
            td.rounded_rectangle([70, 0, 220, 440], 75, fill=(190, 140, 104, 255)); td.ellipse([90, 12, 200, 104], fill=(206, 156, 118, 255))
            td.rounded_rectangle([108, 24, 182, 46], 10, fill=(236, 214, 190, 255))
            thumb = thumb.rotate(18, resample=Image.BICUBIC, expand=True)
            sh = Image.new("RGBA", thumb.size, (0, 0, 0, 0)); sh.putalpha(thumb.getchannel("A").point(lambda v: int(v * .35)))
            im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)), (int(tx - 90), int(ty - 6)))
            im.alpha_composite(thumb, (int(tx - 110), int(ty - 40)))
    else:  # offer: email, large and readable
        d.ellipse([px + 46, py + 112, px + 134, py + 200], fill=(37, 99, 235, 255))
        d.text((px + 90, py + 156), "M", font=F("Inter-ExtraBold.otf", 50), fill="white", anchor="mm")
        d.text((px + 160, py + 112), "Meridian Tech HR", font=F("Inter-Bold.otf", 52), fill=(240, 240, 245, 255))
        d.text((px + 160, py + 184), "Job offer  -  just now", font=F("Inter-Medium.otf", 32), fill=(130, 190, 255, 255))
        d.line([px, py + 262, px + pw, py + 262], fill=(255, 255, 255, 28), width=2)
        a1 = sm((lt - .25) / .4)
        yb = py + 320 + int((1 - a1) * 40)
        d.rounded_rectangle([px + 36, yb, px + pw - 36, yb + 700], 52, fill=(236, 242, 255, int(255 * a1)))
        d.text((px + 84, yb + 60), "Congratulations,\nHamza!", font=F("Inter-ExtraBold.otf", 88), fill=(20, 34, 74, int(255 * a1)), spacing=6)
        d.text((px + 84, yb + 290), "We are pleased to offer\nyou the position.", font=F("Inter-Bold.otf", 66), fill=(40, 52, 90, int(255 * a1)), spacing=14)
        if lt > 1.6:
            a2 = sm((lt - 1.6) / .4)
            d.rounded_rectangle([px + 84, yb + 560, px + 560, yb + 650], 45, fill=(46, 160, 90, int(255 * a2)))
            d.text((px + 322, yb + 606), "You got the job", font=F("Inter-Bold.otf", 42), fill=(255, 255, 255, int(255 * a2)), anchor="mm")
    return im

def laptop_screen(t, lt, mode):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im, "RGBA")
    lx, ly, lw, lh = 30, 360, 1020, 700
    d.rounded_rectangle([lx - 20, ly - 20, lx + lw + 20, ly + lh + 20], 34, fill=(188, 192, 200, 255))
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], 18, fill=(246, 247, 250, 255))
    d.polygon([(lx - 60, ly + lh + 20), (lx + lw + 60, ly + lh + 20), (lx + lw + 110, ly + lh + 150), (lx - 110, ly + lh + 150)], fill=(170, 174, 184, 255))
    for r in range(4):
        for c in range(14):
            d.rounded_rectangle([lx - 20 + c * 74 + r * 8, ly + lh + 44 + r * 24, lx + 48 + c * 74 + r * 8, ly + lh + 62 + r * 24], 5, fill=(70, 74, 86, 255))
    if mode == "cv":
        d.rectangle([lx, ly, lx + lw, ly + 84], fill=(37, 99, 235, 255))
        d.text((lx + 36, ly + 18), "Hamza Ahmed", font=F("Inter-ExtraBold.otf", 46), fill="white")
        d.text((lx + lw - 36, ly + 28), "Curriculum Vitae", font=F("Inter-Medium.otf", 32), fill=(215, 228, 255, 255), anchor="ra")
        secs = [("Experience", ["Junior Analyst, Meridian Tech", "Weekly reports, data cleanup"]),
                ("Skills", ["Excel, SQL, Power BI", "Clear communication"]),
                ("Education", ["BBA, Business Analytics, 2022", "Dean's list, two semesters"]),
                ("Languages", ["English, Urdu, Punjabi"])]
        y = ly + 112; k = 0
        for hd, lns in secs:
            show = lt > .1 + k * .45
            if show:
                d.text((lx + 44, y), hd.upper(), font=F("Inter-ExtraBold.otf", 32), fill=(37, 99, 235, 255))
                d.line([lx + 44, y + 44, lx + lw - 44, y + 44], fill=(210, 216, 230, 255), width=2)
            y += 58
            for ln in lns:
                if lt > .25 + k * .45 + .12:
                    n = min(len(ln), int((lt - (.25 + k * .45)) / .03))
                    d.text((lx + 60, y), ln[:n], font=F("Inter-Medium.otf", 34), fill=(52, 62, 88, 255))
                y += 50
            y += 14; k += 1
        if lt > 2.1:
            a = sm((lt - 2.1) / .3)
            d.rounded_rectangle([lx + lw - 300, ly + lh - 90, lx + lw - 30, ly + lh - 26], 32, fill=(46, 160, 90, int(255 * a)))
            d.text((lx + lw - 165, ly + lh - 58), "Saved", font=F("Inter-Bold.otf", 34), fill=(255, 255, 255, int(255 * a)), anchor="mm")
    else:  # job search & applications
        d.rectangle([lx, ly, lx + lw, ly + 74], fill=(24, 28, 40, 255))
        d.rounded_rectangle([lx + 24, ly + 14, lx + 700, ly + 60], 23, fill=(54, 60, 80, 255))
        q = "junior analyst jobs"
        n = min(len(q), int(lt / .08))
        d.text((lx + 50, ly + 22), q[:n], font=F("Inter-Medium.otf", 32), fill=(240, 240, 250, 255))
        jobs = [("Junior Analyst", "Meridian Tech"), ("Data Associate", "Northwind"), ("Operations Executive", "Pak Logistics")]
        for i, (a_, b_) in enumerate(jobs):
            st = .9 + i * .25
            a = sm((lt - st) / .3)
            if a <= 0: continue
            yy = ly + 110 + i * 170 + int((1 - a) * 30)
            d.rounded_rectangle([lx + 30, yy, lx + lw - 30, yy + 148], 22, fill=(255, 255, 255, 255), outline=(214, 220, 232, 255), width=3)
            d.text((lx + 62, yy + 26), a_, font=F("Inter-Bold.otf", 40), fill=(24, 30, 50, 255))
            d.text((lx + 62, yy + 86), b_, font=F("Inter-Medium.otf", 30), fill=(100, 110, 134, 255))
            ap = 1.4 + i * .6
            sent = lt > ap + .35
            col = (46, 160, 90, 255) if sent else (37, 99, 235, 255)
            press = .94 if ap <= lt <= ap + .12 else 1.0
            d.rounded_rectangle([lx + lw - 330, yy + 38, lx + lw - 62, yy + 112], 36, fill=col)
            d.text((lx + lw - 196, yy + 75), "Sent" if sent else "Apply", font=F("Inter-Bold.otf", 36), fill="white", anchor="mm")
            if sent and lt < ap + 1.1:
                u = sm((lt - ap - .35) / .25)
                d.rounded_rectangle([lx + 140, ly + lh - 120 + int((1 - u) * 20), lx + lw - 140, ly + lh - 40], 40, fill=(24, 28, 40, int(235 * u)))
                d.text((lx + lw / 2, ly + lh - 80), "Application sent", font=F("Inter-Bold.otf", 38), fill=(120, 230, 160, int(255 * u)), anchor="mm")
    return im

def index_card(img, lt):
    d = ImageDraw.Draw(img, "RGBA")
    a = sm(lt / .4)
    x, y = 70, 1450
    d.rounded_rectangle([x, y, x + 440, y + 230], 18, fill=(255, 250, 220, int(255 * a)), outline=(200, 180, 110, int(255 * a)), width=3)
    d.text((x + 28, y + 24), "Interview", font=F("Inter-ExtraBold.otf", 34), fill=(120, 80, 20, int(255 * a)))
    for i, s in enumerate(("Tell me about yourself", "Why this role?", "My strengths")):
        d.text((x + 28, y + 80 + i * 44), "- " + s, font=F("Inter-Medium.otf", 30), fill=(70, 60, 40, int(255 * a)))

# ------------------------------------------------------------------ scene pieces
def kitchen_bg(t, x0, blur=2.2): return bg_layer(SCN["kitchen"], t, x0, 2.0, blur)
def desk_bg(t, blur=4.0): return bg_layer(SCN["desk"], t, 2 * 800 - 540, 2.0, blur)
def office_bg(t, x0=380, blur=3.0): return bg_layer(SCN["office"], t, x0, 2.0, blur)

def table_fg(img, t, sl=None, spread=False):
    img.alpha_composite(prop("table"))
    it = [prop_plate(300, 1560, 150), prop_cup(860, 1600), prop_bowl(lerp(1000, 520, sl) if sl is not None else 700, 1640, "#4f8a3a", 76)]
    if spread:
        it = [prop_plate(260, 1570, 150), prop_plate(560, 1650, 130), prop_cup(880, 1590), prop_bowl(730, 1560, "#4f8a3a", 70), prop_bowl(430, 1500, "#c9712f", 60)]
    img.alpha_composite(svgfull("".join(it)))
    steam(img, 880, 1500, t)

def desk_fg(img):
    d = svgfull('<rect x="0" y="1400" width="1080" height="520" fill="#7c5a3c"/><rect x="0" y="1400" width="1080" height="12" fill="#b88a5a"/>'
                '<rect x="90" y="1450" width="260" height="170" rx="10" fill="#f4f6f8"/><rect x="104" y="1464" width="232" height="140" fill="#e1e6ee"/>'
                '<rect x="640" y="1470" width="180" height="140" rx="8" fill="#fff"/><rect x="660" y="1494" width="130" height="10" fill="#aab"/><rect x="660" y="1516" width="100" height="10" fill="#aab"/>'
                '<path d="M880,1500 L890,1440 L950,1440 L960,1500 Z" fill="#2f6fd0"/>')
    img.alpha_composite(d)

def walk(t, t0, t1, x0, x1):
    u = sm((t - t0) / (t1 - t0))
    x = lerp(x0, x1, u)
    moving = 0 < (t - t0) < (t1 - t0)
    bob = abs(math.sin((t - t0) * 7.5)) * 9 if moving else 0
    return x, bob

# ------------------------------------------------------------------ main frame
def frame(t):
    sh = next(n for n, _ in SHOTS if T0[n][0] <= t < T0[n][1]) if t < TOTAL else "END"
    a, b = T0[sh]; lt = t - a; dur = b - a; u = lt / dur
    gname = "morning"; post_push = 1.0; ppx, ppy = 540, 960
    img = None
    fade = 1.0
    if sh == "A":
        gname = "night"
        img = desk_bg(t, 5.5)
        put(img, "hn", t, 540, 975, 1.12 * (1 + .06 * u), side=-1, col=(80, 120, 220), glow=(40, 66, 130), kl=.12)
    elif sh == "B":
        gname = "night"
        img = desk_bg(t, 14)
        img = Image.fromarray(np.clip(to_arr(img) * .30, 0, 255).astype(np.uint8)).convert("RGBA")
        img.alpha_composite(phone_screen(t, lt, "type"))
    elif sh == "C":
        gname = "night"
        img = bg_layer(SCN["desk"], t, 2 * 800 - 640, 2.0, 3.0)
        put(img, "hn", t, 560, 800, .80 + .03 * u, side=-1, col=(80, 120, 220), kl=.12)
        img.alpha_composite(prop("boxid"))
        post_push = 1.0 + .05 * u
    elif sh in ("M", "L", "N"):
        img = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    elif sh == "K1":   # establishing -> medium two-shot, push in
        img = kitchen_bg(t, 820)
        k = .70 + .12 * sm(u)
        sway = math.sin(t * 2.2) * 4
        put(img, "am", t, 800 + sway, 960, k, side=-1)
        put(img, "hh", t, 280, 1020, k, side=1)
        rays(img, 820)
        table_fg(img, t)
    elif sh == "K2":   # CU Hamza looking at Ammi
        img = kitchen_bg(t, 60, 5)
        put(img, "hh", t, 520, 985, 1.14 + .03 * u, side=-1)
        rays(img, 60, a=.2)
    elif sh == "K3":   # CU Ammi reacting
        img = kitchen_bg(t, 700, 5)
        put(img, "am", t, 560, 985, 1.14 + .04 * u, side=-1)
    elif sh == "K4":   # OTS over Ammi's shoulder on Hamza
        img = kitchen_bg(t, 40, 6)
        put(img, "hh", t, 660, 985, 1.02 + .02 * u, side=-1)
        rays(img, 40, a=.18)
        silhouette(img, "am", t, 40, 1180, 1.6, 12)
    elif sh == "K5":
        img = kitchen_bg(t, 700, 5)
        put(img, "am", t, 540, 985, 1.14 + .05 * u, side=-1)
    elif sh == "K6":   # detail: chutney slides to Hamza
        img = kitchen_bg(t, 400, 14)
        s = sm(lt / 1.4)
        img.alpha_composite(svgfull(prop_plate(470, 1210, 270) + prop_bowl(lerp(1050, 640, s), 1380, "#4f8a3a", 130) + prop_cup(920, 1260, 92)))
        steam(img, 920, 1110, t)
    elif sh == "K7":
        img = kitchen_bg(t, 820)
        put(img, "am", t, 800, 960, .84, side=-1)
        put(img, "hh", t, 280, 1020, .84, side=1)
        rays(img, 820)
        table_fg(img, t)
        post_push = 1.0 + .03 * u
    elif sh == "J1":
        gname = "warm"
        img = desk_bg(t, 16)
        img = Image.fromarray(np.clip(to_arr(img) * .6, 0, 255).astype(np.uint8)).convert("RGBA")
        img.alpha_composite(laptop_screen(t, lt, "cv"))
        caption(img, "Updating the CV", a + 1.3, b - .1, t, 190)
    elif sh == "J2":
        gname = "warm"
        img = desk_bg(t, 16)
        img = Image.fromarray(np.clip(to_arr(img) * .6, 0, 255).astype(np.uint8)).convert("RGBA")
        img.alpha_composite(laptop_screen(t, lt, "jobs"))
        caption(img, "Searching and applying", a + .1, b - .2, t, 190)
    elif sh == "J3":
        gname = "warm"
        img = desk_bg(t, 4.5)
        put(img, "hh", t, 540, 960, 1.04 + .03 * u, side=-1)
        index_card(img, lt)
        if lt > 2.1:
            c = sm((lt - 2.1) / .7)
            img.alpha_composite(svgfull(prop_cup(lerp(1300, 860, c), 1640, 74)))
            if c > .6: steam(img, 860, 1520, t)
    elif sh == "J4":   # get ready and leave
        img = kitchen_bg(t, 820)
        put(img, "am", t, 800 + math.sin(t * 2) * 3, 950, .72, side=-1)
        x, bob = walk(t, at("J4", 2.0), at("J4", 3.3), 430, -260)
        put(img, "hs", t, x, 1010 - bob, .74, side=1)
        rays(img, 820)
        table_fg(img, t)
        if lt < 1.0: pass
    elif sh == "I1":   # establishing office, Hamza enters
        gname = "bright"
        img = office_bg(t, 380)
        put(img, "dn", t, 260, 1020, .62, side=-1)
        x, bob = walk(t, a + .1, a + 1.5, 1250, 800)
        put(img, "hs", t, x, 1020 - bob + (14 * sm((lt - 1.6) / .4) if lt > 1.6 else 0), .64, side=-1)
        desk_fg(img)
    elif sh == "I2":   # greeting two-shot
        gname = "bright"
        img = office_bg(t, 380)
        put(img, "dn", t, 280, 1010, .80, side=-1)
        put(img, "hs", t, 800, 1024, .82, side=-1)
        desk_fg(img)
        post_push = 1.0 + .03 * u
    elif sh == "I3":   # OTS over interviewer onto Hamza
        gname = "bright"
        img = office_bg(t, 640, 5)
        put(img, "hs", t, 650, 985, 1.02 + .03 * u, side=-1)
        silhouette(img, "dn", t, 20, 1180, 1.7, 12, shade=(24, 20, 26))
    elif sh == "I4":   # interviewer reaction
        gname = "bright"
        img = office_bg(t, 100, 5)
        put(img, "dn", t, 540, 990, 1.12, side=-1)
    elif sh == "I5":   # Hamza more confident
        gname = "bright"
        img = office_bg(t, 640, 5)
        put(img, "hs", t, 540, 990, 1.14 + .03 * u, side=-1)
    elif sh == "P1":   # leaving the office: the phone buzzes
        gname = "bright"
        img = bg_layer(SCN["street"], t, 330, 2.0, 2.6)
        x, bob = walk(t, a, a + 1.0, 1250, 600)
        put(img, "hs", t, x, 1030 - bob, .70, side=-1)
        img.alpha_composite(svgfull('<rect x="0" y="1400" width="1080" height="520" fill="#a9a59c"/><rect x="0" y="1400" width="1080" height="14" fill="#d6d2c8"/>'))
        post_push = 1.0 + .03 * u
    elif sh == "P2":   # the offer email, large and readable
        gname = "bright"
        img = bg_layer(SCN["street"], t, 330, 2.0, 16)
        img = Image.fromarray(np.clip(to_arr(img) * .45, 0, 255).astype(np.uint8)).convert("RGBA")
        img.alpha_composite(phone_screen(t, lt, "offer"))
    elif sh == "P3":   # reaction: surprise, disbelief, smile
        gname = "bright"
        img = bg_layer(SCN["street"], t, 280, 2.0, 6)
        put(img, "hs", t, 540, 985, 1.14 + .05 * u, side=-1)
    elif sh == "H":    # that evening: Hamza walks in
        gname = "warm"
        img = kitchen_bg(t, 820)
        put(img, "am", t, 800 + math.sin(t * 2) * 3, 950, .80, side=-1)
        x, bob = walk(t, a + .1, a + 1.5, 1250, 280)
        put(img, "hs", t, x, 1020 - bob, .82, side=1)
        rays(img, 820, a=.2)
        table_fg(img, t)
        caption(img, "That evening", a + .1, a + 1.6, t, 190)
    elif sh == "O4":
        gname = "bright"
        img = kitchen_bg(t, 820)
        put(img, "am", t, 800, 950, .84, side=-1)
        put(img, "hs", t, 280, 1020, .86, side=1)
        rays(img, 820, a=.2)
        table_fg(img, t)
    elif sh == "O5":
        gname = "bright"
        img = kitchen_bg(t, 700, 5)
        put(img, "am", t, 560, 985, 1.14 + .04 * u, side=-1)
    elif sh == "Z":
        gname = "warm"
        img = kitchen_bg(t, 820)
        put(img, "am", t, 800, 950, .86, side=-1)
        put(img, "hs", t, 280, 1020, .88, side=1)
        rays(img, 820, a=.24)
        table_fg(img, t, spread=True)
        post_push = 1.0 + .07 * u
    elif sh == "END":
        gname = "warm"
        img = kitchen_bg(t, 820)
    img = push_zoom(img, post_push, ppx, ppy)
    img = finish(img, gname, t)
    if sh == "A": FL.hook_text(img, lt)
    if sh == "C": caption(img, "Yesterday, Hamza lost his job.", a + .3, b - .2, t, 250, 54)
    if sh == "K1": caption(img, "The next morning", a + .1, a + 1.5, t, 190)
    if sh == "J1": caption(img, "A few days later", a + .1, a + 1.2, t, 190)
    subtitle(img, t)
    if sh == "C" and lt > 2.8: fade = sm((3.5 - lt) / .7)
    if sh == "A" and lt < .5: fade = sm(lt / .5)
    if sh == "K1" and lt < .5: fade = sm(lt / .5)
    if sh == "Z" and lt > 3.4: fade = 1 - .6 * sm((lt - 3.4) / 1.3)
    if sh == "END": fade = .4 * sm(1 - lt / 1.0)
    if fade < 1.0:
        img = Image.fromarray((np.asarray(img.convert("RGB"), np.float32) * fade).astype(np.uint8)).convert("RGBA")
    if (sh == "Z" and lt > 3.6) or sh == "END":
        d = ImageDraw.Draw(img, "RGBA")
        if sh == "Z": al1 = sm((lt - 3.6) / .7)
        else: al1 = sm((dur - lt) / .6)
        for i, ln in enumerate(["Sometimes, the end", "of one chapter is the", "beginning of", "something better."]):
            d.text((W / 2, 700 + i * 98), ln, font=F("Inter-BoldItalic.otf", 76), fill=(255, 255, 255, int(255 * al1)), anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0, int(120 * al1)))
        if sh == "END":
            al2 = sm((lt - .4) / .6) * sm((dur - lt) / .5)
            d.text((W / 2, 1140), "U N S A I D   S T O R I E S", font=F("Inter-ExtraBold.otf", 52), fill=(255, 214, 90, int(255 * al2)), anchor="mm")
    return img.convert("RGB")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "info":
        print("TOTAL", TOTAL, int(TOTAL * FPS))
        for n, (a, b) in T0.items(): print(n, round(a, 2), round(b, 2))
    elif cmd == "sheet":
        out = sys.argv[2]; ts = [float(x) for x in sys.argv[3:]]
        w = 270; rows = (len(ts) + 7) // 8
        sh = Image.new("RGB", (w * min(8, len(ts)), 480 * rows))
        for i, t in enumerate(ts):
            sh.paste(frame(t).resize((w, 480)), ((i % 8) * w, (i // 8) * 480))
        sh.save(out)
    elif cmd == "frame":
        frame(float(sys.argv[3])).save(sys.argv[2])
    elif cmd == "render":
        import subprocess, os
        out, f0, f1 = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + ".tmp.mp4"], stdin=subprocess.PIPE)
        for i in range(f0, f1):
            p.stdin.write(np.asarray(frame(i / FPS)).tobytes())
        p.stdin.close(); p.wait(); os.rename(out + ".tmp.mp4", out)
