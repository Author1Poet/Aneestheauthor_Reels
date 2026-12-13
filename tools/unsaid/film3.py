"""UNSAID STORIES - data-driven episode engine (cinematic format). Usage: python3 film3.py <episode_module> info|sheet|frame|render ..."""
import sys, math, textwrap, importlib, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import film2 as B
import film as FL
from film import F, sm, lerp, Track, svgfull, prop_cup, prop_plate, bg_layer, to_arr, SCN, GRADE
import actor as A
import scenes as SC

W, H, FPS = 1080, 1920, 30
SCN["market"] = B.Street("FRESH BAZAAR")
SCN["cafe"] = SC.Scene("cafe", cx=320, variant="closing", seed=2)
SCN["bed_night"] = SC.Scene("bedroom", cx=320, variant="night", seed=4)
SCN["living"] = SC.Scene("livingroom", cx=320, variant=None, seed=6)

EP = None; T0 = {}; TOTAL = 0; LINES = []; ACT = {}; TR = {}; SHOT = {}

def load(modname):
    global EP, T0, TOTAL, LINES, ACT, TR, SHOT
    EP = importlib.import_module(modname).EP
    t = 0.0; T0 = {}; SHOT = {}
    for s in EP["shots"]:
        T0[s["n"]] = (t, t + s["d"]); SHOT[s["n"]] = s; t += s["d"]
    TOTAL = t
    LINES = [(EP["cast"][k][1], T0[sh][0] + a, T0[sh][0] + b, txt, k, emo) for (sh, a, b, k, txt, emo) in EP["lines"]]
    TR = {k: Track(*v[3]) for k, v in EP["cast"].items()}
    build_tracks()
    ACT = {k: A.Actor(v[0], TR[k].k, seed=v[2]) for k, v in EP["cast"].items()}
    B.LINES = [(w, a, b, txt) for (w, a, b, txt, k, e) in LINES]
    B.WHO = {k: v[1] for k, v in EP["cast"].items()}
    B.ACT = ACT
    B.LINES_FULL = LINES
    return EP

def build_tracks():
    for s in EP["shots"]:
        a0 = T0[s["n"]][0]
        for ao in s.get("actors", []):
            k = ao["k"]; tr = TR[k]
            emo = ao.get("emo", "neutral"); look = ao.get("look", "right"); pose = ao.get("pose", "chest")
            ev = [(0.0, "set", dict(emo=emo, look=look, pose=pose, typing=ao.get("typing", False), blend=ao.get("blend", .5)))]
            for (off, e2, l2, *rest) in ao.get("chg", []):
                ev.append((off, "set", dict(emo=e2, look=l2, blend=rest[0] if rest else .5, **({"pose": rest[1]} if len(rest) > 1 else {}))))
            for (w, a, b, txt, kk, e) in LINES:
                if kk == k and a0 <= a < T0[s["n"]][1]:
                    ev.append((a - a0, "talk", dict(t0=a, t1=b, emo=e or emo, look=look)))
            ev.sort(key=lambda x: x[0])
            cur = dict(emo=emo, look=look)
            for off, kind, kw in ev:
                if kind == "set":
                    tr.set(a0 + off, **kw); cur = dict(emo=kw["emo"], look=kw["look"])
                else:
                    tr.talk(kw["t0"], kw["t1"], emo=kw["emo"], look=kw["look"])
                    tr.set(kw["t1"] + .06, cur["emo"], look=cur["look"], blend=.5)

# ------------------------------------------------------------------ subtitles
SUBCOL = [(160, 205, 255), (255, 214, 120), (255, 170, 200), (190, 235, 170)]
def subtitle(img, t):
    cur = None
    for (who, a, b, text, k, e) in LINES:
        if a - .05 <= t <= b + .5: cur = (who, a, b, text, k)
    if not cur: return
    who, a, b, text, k = cur
    al = min(sm((t - a + .05) / .15), sm((b + .5 - t) / .25))
    d = ImageDraw.Draw(img, "RGBA")
    f = F("Inter-Bold.otf", 58)
    lines = textwrap.wrap(text, 27)
    y = 1330 - (len(lines) - 1) * 36
    col = EP["cast"][k][4] if len(EP["cast"][k]) > 4 else (255, 255, 255)
    fl = F("Inter-SemiBold.otf", 32)
    wl = d.textlength(who, font=fl) + len(who) * 4
    x = (W - wl) / 2
    for ch in who:
        d.text((x, y - 68), ch, font=fl, fill=col + (int(255 * al),), stroke_width=3, stroke_fill=(0, 0, 0, int(200 * al)))
        x += d.textlength(ch, font=fl) + 4
    for i, ln in enumerate(lines):
        d.text((W / 2, y + i * 72), ln, font=f, fill=(255, 255, 255, int(255 * al)), anchor="mt", stroke_width=6, stroke_fill=(0, 0, 0, int(215 * al)))

def hook(img, t):
    lines = EP["hook"]
    if t > 4.0: return
    d = ImageDraw.Draw(img, "RGBA")
    f = F("Inter-ExtraBold.otf", EP.get("hook_size", 84))
    al_all = sm((EP.get("hook_dur", 3.6) - t) / .5) * sm((t - .1) / .2)
    if al_all <= 0: return
    y = 300; n = 0
    for ln in lines:
        text = " ".join(w for w, _ in ln)
        tw = d.textlength(text, font=f); x = (W - tw) / 2
        for (w, hl) in ln:
            al = sm((t - (.35 + n * .32)) / .25) * al_all; n += 1
            ww = d.textlength(w + " ", font=f)
            if al > 0:
                if hl:
                    d.rounded_rectangle([x - 10, y + 6, x + d.textlength(w, font=f) + 10, y + 100], 14, fill=(255, 214, 90, int(255 * al)))
                    d.text((x, y), w, font=f, fill=(20, 18, 14, int(255 * al)))
                else:
                    d.text((x, y), w, font=f, fill=(255, 255, 255, int(255 * al)), stroke_width=4, stroke_fill=(0, 0, 0, int(200 * al)))
            x += ww
        y += 112

def title_tag(img, t):
    """small series / episode tag, readable by OCR and by viewers (visual SEO)"""
    al = sm((t - .2) / .4) * sm((3.9 - t) / .4)
    if al <= 0: return
    d = ImageDraw.Draw(img, "RGBA")
    d.text((W / 2, 120), "UNSAID STORIES  ·  EP " + str(EP["num"]), font=F("Inter-ExtraBold.otf", 34), fill=(255, 214, 90, int(255 * al)), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, int(180 * al)))
    d.text((W / 2, 168), EP["tagline"], font=F("Inter-SemiBold.otf", 30), fill=(255, 255, 255, int(230 * al)), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, int(180 * al)))

# ------------------------------------------------------------------ screens
def chat_screen(lt, cfg):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im, "RGBA")
    px, py, pw, ph = 50, 170, 980, 1500
    d.rounded_rectangle([px - 16, py - 16, px + pw + 16, py + ph + 16], 100, fill=(6, 6, 10, 255))
    d.rounded_rectangle([px, py, px + pw, py + ph], 86, fill=(18, 20, 28, 255))
    d.rounded_rectangle([px + pw / 2 - 100, py + 20, px + pw / 2 + 100, py + 66], 23, fill=(0, 0, 0, 255))
    d.ellipse([px + 46, py + 112, px + 134, py + 200], fill=cfg.get("av", (150, 70, 90)) + (255,))
    d.text((px + 90, py + 156), cfg["name"][0], font=F("Inter-ExtraBold.otf", 46), fill="white", anchor="mm")
    d.text((px + 160, py + 112), cfg["name"], font=F("Inter-Bold.otf", 56), fill=(240, 240, 245, 255))
    d.text((px + 160, py + 184), cfg.get("status", "online"), font=F("Inter-Medium.otf", 32), fill=(110, 200, 140, 255))
    d.line([px, py + 262, px + pw, py + 262], fill=(255, 255, 255, 28), width=2)
    if cfg.get("day"):
        d.text((px + pw / 2, py + 300), cfg["day"], font=F("Inter-SemiBold.otf", 30), fill=(150, 156, 176, 255), anchor="mm")
    ft = F("Inter-Medium.otf", 46)
    y = py + 350
    for m in cfg["msgs"]:
        if lt < m["t"]: continue
        al = sm((lt - m["t"]) / .25); out = m["side"] == "out"
        lines = textwrap.wrap(m["text"], 24)
        bw = max(d.textlength(l, font=ft) for l in lines) + 70; bh = 36 + 62 * len(lines)
        x0 = px + pw - 40 - bw if out else px + 40
        yy = y + int((1 - al) * 24)
        d.rounded_rectangle([x0, yy, x0 + bw, yy + bh], 44, fill=((86, 74, 230, int(255 * al)) if out else (44, 48, 64, int(255 * al))))
        for i, l in enumerate(lines):
            d.text((x0 + 35, yy + 22 + i * 62), l, font=ft, fill=(246, 246, 252, int(255 * al)))
        if m.get("tag") and lt > m["t"] + .4:
            d.text((x0 + bw if out else x0, yy + bh + 12), m["tag"], font=F("Inter-SemiBold.otf", 30), fill=(130, 190, 255, 255), anchor="ra" if out else "la")
            bh += 50
        y += bh + 30
    ty = cfg.get("typing")
    if ty and ty["t0"] <= lt:
        full = ty["text"]; n = min(len(full), int((lt - ty["t0"]) / ty.get("speed", .045)))
        txt = full[:n]
        by = py + ph - 200
        d.rounded_rectangle([px + 34, by, px + pw - 130, by + 116], 58, fill=(34, 38, 50, 255))
        d.text((px + 70, by + 34), txt[-30:], font=F("Inter-Medium.otf", 44), fill=(245, 245, 252, 255))
        sx, sy = px + pw - 70, by + 58
        d.ellipse([sx - 52, sy - 52, sx + 52, sy + 52], fill=(100, 90, 240, 255))
        d.polygon([(sx - 17, sy + 16), (sx, sy - 22), (sx + 17, sy + 16), (sx, sy + 7)], fill=(255, 255, 255, 255))
    return im

def card_screen(lt, cfg):
    """generic big-text phone card (notification, photo caption, letter)"""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im, "RGBA")
    px, py, pw, ph = 50, 170, 980, 1500
    d.rounded_rectangle([px - 16, py - 16, px + pw + 16, py + ph + 16], 100, fill=(6, 6, 10, 255))
    d.rounded_rectangle([px, py, px + pw, py + ph], 86, fill=(18, 20, 28, 255))
    d.rounded_rectangle([px + pw / 2 - 100, py + 20, px + pw / 2 + 100, py + 66], 23, fill=(0, 0, 0, 255))
    d.ellipse([px + 46, py + 112, px + 134, py + 200], fill=cfg.get("av", (37, 99, 235)) + (255,))
    d.text((px + 90, py + 156), cfg["name"][0], font=F("Inter-ExtraBold.otf", 50), fill="white", anchor="mm")
    d.text((px + 160, py + 112), cfg["name"], font=F("Inter-Bold.otf", 52), fill=(240, 240, 245, 255))
    d.text((px + 160, py + 184), cfg.get("sub", "just now"), font=F("Inter-Medium.otf", 32), fill=(130, 190, 255, 255))
    a1 = sm((lt - .25) / .4); yb = py + 320 + int((1 - a1) * 40)
    d.rounded_rectangle([px + 36, yb, px + pw - 36, yb + 900], 52, fill=(236, 242, 255, int(255 * a1)))
    d.text((px + 84, yb + 60), cfg["head"], font=F("Inter-ExtraBold.otf", 78), fill=(20, 34, 74, int(255 * a1)), spacing=6)
    d.text((px + 84, yb + 60 + 100 * (cfg["head"].count("\n") + 1) + 40), cfg["body"], font=F("Inter-Bold.otf", 60), fill=(40, 52, 90, int(255 * a1)), spacing=14)
    if cfg.get("chip") and lt > 1.6:
        a2 = sm((lt - 1.6) / .4)
        d.rounded_rectangle([px + 84, yb + 740, px + 640, yb + 836], 48, fill=(46, 160, 90, int(255 * a2)))
        d.text((px + 362, yb + 788), cfg["chip"], font=F("Inter-Bold.otf", 42), fill=(255, 255, 255, int(255 * a2)), anchor="mm")
    return im

# ------------------------------------------------------------------ foreground props
def fg_table(img, t, items=("cup",)):
    img.alpha_composite(svgfull('<rect x="0" y="1420" width="1080" height="500" fill="#6b4a30"/><rect x="0" y="1420" width="1080" height="14" fill="#a8794a"/>'))
    it = []
    if "cup" in items: it.append(prop_cup(860, 1500, 84))
    if "cup2" in items: it.append(prop_cup(220, 1520, 84))
    if "plate" in items: it.append(prop_plate(520, 1580, 150))
    img.alpha_composite(svgfull("".join(it)))
    FL.steam(img, 860, 1400, t) if "cup" in items else None

def fg_sofa(img, t=0):
    img.alpha_composite(svgfull('<rect x="0" y="1480" width="1080" height="440" fill="#3a4636"/><rect x="0" y="1480" width="1080" height="12" fill="#56674c"/>'))

def fg_bed(img, t=0):
    img.alpha_composite(svgfull('<path d="M0,1480 Q540,1430 1080,1480 L1080,1920 L0,1920 Z" fill="#b8566f"/><path d="M0,1480 Q540,1430 1080,1480" stroke="#d98aa0" stroke-width="10" fill="none"/>'))

def fg_flowers(img, t, x=800, y=1380):
    s = []
    for i in range(7):
        dx = (i - 3) * 46; s.append('<path d="M%d,%d L%d,%d" stroke="#3f7a3a" stroke-width="12"/>' % (x + dx * .4, y + 300, x + dx, y + 40 - abs(i - 3) * 18))
    for i in range(7):
        dx = (i - 3) * 46; yy = y + 40 - abs(i - 3) * 18
        for (ox, oy) in ((-22, -10), (22, -10), (0, -30), (-14, 16), (14, 16)):
            s.append(f'<circle cx="{x + dx + ox}" cy="{yy + oy}" r="26" fill="#fffaf0"/>')
        s.append(f'<circle cx="{x + dx}" cy="{yy}" r="11" fill="#f2d98a"/>')
    img.alpha_composite(svgfull("".join(s)))

def fg_basket(img, t=0):
    s = '<ellipse cx="540" cy="1640" rx="300" ry="44" fill="#000" opacity=".25"/><path d="M270,1540 L810,1540 L770,1680 Q540,1720 310,1680 Z" fill="#b07a3c"/><path d="M270,1540 L810,1540" stroke="#d9a35e" stroke-width="12"/>'
    for i,(x,y,c) in enumerate(((380,1500,"#2a2f3a"),(520,1488,"#3a2a2a"),(660,1500,"#22303a"),(450,1470,"#2f3a2a"))):
        s += f'<rect x="{x}" y="{y}" width="100" height="190" rx="14" fill="{c}" transform="rotate({(-14+i*9)} {x+50} {y+95})"/>'
    img.alpha_composite(svgfull(s))

FG = dict(table=fg_table, sofa=fg_sofa, bed=fg_bed)

# ------------------------------------------------------------------ main frame
def dim(img, k):
    return Image.fromarray(np.clip(to_arr(img) * k, 0, 255).astype(np.uint8)).convert("RGBA")

def frame(t):
    n = next((s["n"] for s in EP["shots"] if T0[s["n"]][0] <= t < T0[s["n"]][1]), EP["shots"][-1]["n"])
    S = SHOT[n]; a, b = T0[n]; lt = t - a; dur = b - a; u = lt / dur
    bgk, x0, blur = S["bg"][:3]
    img = bg_layer(SCN[bgk], t, x0, 2.0, blur)
    if len(S["bg"]) > 3: img = dim(img, S["bg"][3])
    scr = S.get("screen")
    if scr:
        img.alpha_composite((chat_screen if scr[0] == "chat" else card_screen)(lt, scr[1]))
    for ao in S.get("actors", []):
        cx, cy, k = ao["cx"], ao["cy"], ao.get("k_", 1.0) * (1 + ao.get("zoom", 0) * u)
        if "walk" in ao:
            wx0, wx1, w0, w1 = ao["walk"]
            cx, bob = B.walk(t, a + w0, a + w1, wx0, wx1); cy = cy - bob
        B.put(img, ao["k"], t, cx, cy, k, side=ao.get("side", -1), col=ao.get("col", (255, 196, 130)), glow=ao.get("glow"), kl=ao.get("kl", .22))
    if S.get("ots"):
        o = S["ots"]; B.silhouette(img, o["k"], t, o["cx"], o["cy"], o["k_"], o.get("blur", 12), shade=o.get("shade", (16, 12, 18)))
    for f in S.get("fg", []):
        if f == "flowers": fg_flowers(img, t)
        elif f == "basket": fg_basket(img, t)
        elif f == "ktable": B.table_fg(img, t)
        elif f == "ground": img.alpha_composite(svgfull('<rect x="0" y="1400" width="1080" height="520" fill="#a9a59c"/><rect x="0" y="1400" width="1080" height="14" fill="#d6d2c8"/>'))
        else: FG[f](img, t) if f != "table" else fg_table(img, t, S.get("items", ("cup",)))
    if S.get("rays"): B.rays(img, S["rays"], a=.2)
    img = B.push_zoom(img, 1.0 + S.get("push", 0) * u, 540, 960)
    img = B.finish(img, S.get("grade", "warm"), t)
    if n == EP["shots"][0]["n"]:
        hook(img, lt); title_tag(img, lt)
    if S.get("cap"):
        text, c0, c1 = S["cap"][:3]; y = S["cap"][3] if len(S["cap"]) > 3 else 190
        FL.caption(img, text, a + c0, a + c1, t, y, 54)
    subtitle(img, t)
    fade = 1.0
    if n == EP["shots"][0]["n"] and lt < .5: fade = sm(lt / .5)
    if S.get("quote"):
        fade = 1 - .6 * sm((lt - (dur - 1.2)) / 1.0) if lt > dur - 1.2 else 1.0
    if S.get("end"): fade = .4 * sm(1 - lt / 1.0) + .0
    if fade < 1.0:
        img = Image.fromarray((np.asarray(img.convert("RGB"), np.float32) * fade).astype(np.uint8)).convert("RGBA")
    if S.get("quote") and lt > dur - 1.1 or S.get("end"):
        d = ImageDraw.Draw(img, "RGBA")
        al1 = sm((lt - (dur - 1.1)) / .7) if S.get("quote") else sm((dur - lt) / .6)
        for i, ln in enumerate(EP["quote"]):
            d.text((W / 2, 640 + i * 98), ln, font=F("Inter-BoldItalic.otf", 74), fill=(255, 255, 255, int(255 * al1)), anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0, int(120 * al1)))
        if S.get("end"):
            al2 = sm((lt - .4) / .6) * sm((dur - lt) / .5)
            d.text((W / 2, 640 + len(EP["quote"]) * 98 + 80), "U N S A I D   S T O R I E S", font=F("Inter-ExtraBold.otf", 52), fill=(255, 214, 90, int(255 * al2)), anchor="mm")
            d.text((W / 2, 640 + len(EP["quote"]) * 98 + 160), "Episode %d  ·  %s" % (EP["num"], EP["short"]), font=F("Inter-SemiBold.otf", 34), fill=(255, 255, 255, int(220 * al2)), anchor="mm")
    return img.convert("RGB")

if __name__ == "__main__":
    load(sys.argv[1]); cmd = sys.argv[2]
    if cmd == "info":
        print("TOTAL", TOTAL, int(TOTAL * FPS))
        for n, (a, b) in T0.items(): print(n, round(a, 2), round(b, 2))
    elif cmd == "sheet":
        out = sys.argv[3]; ts = [float(x) for x in sys.argv[4:]]
        w = 270; rows = (len(ts) + 7) // 8
        sh = Image.new("RGB", (w * min(8, len(ts)), 480 * rows))
        for i, t in enumerate(ts): sh.paste(frame(t).resize((w, 480)), ((i % 8) * w, (i // 8) * 480))
        sh.save(out)
    elif cmd == "shots":   # contact sheet: mid-point of every shot
        out = sys.argv[3]; ts = [(T0[s["n"]][0] + min(1.4, s["d"] * .6)) for s in EP["shots"]]
        w = 270; rows = (len(ts) + 7) // 8
        sh = Image.new("RGB", (w * min(8, len(ts)), 480 * rows))
        for i, t in enumerate(ts): sh.paste(frame(t).resize((w, 480)), ((i % 8) * w, (i // 8) * 480))
        sh.save(out)
    elif cmd == "frame":
        frame(float(sys.argv[4])).save(sys.argv[3])
    elif cmd == "render":
        out, f0, f1 = sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + ".tmp.mp4"], stdin=subprocess.PIPE)
        for i in range(f0, f1): p.stdin.write(np.asarray(frame(i / FPS)).tobytes())
        p.stdin.close(); p.wait(); os.rename(out + ".tmp.mp4", out)
