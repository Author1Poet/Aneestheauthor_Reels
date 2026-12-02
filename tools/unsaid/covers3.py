import sys, numpy as np
from PIL import Image, ImageDraw
import film3 as F3
from film import F, sm
W,H=1080,1920
def cover(mod, t, lines, hl, out, tag):
    F3.load(mod); F3.LINES.clear()
    img = F3.frame(t).convert("RGBA")
    a = np.asarray(img, np.float32).copy()
    ys = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    g = np.clip((ys - .52) / .3, 0, 1) ** 1.3
    a[..., :3] *= (1 - .88 * g)[..., None]
    img = Image.fromarray(a.astype(np.uint8), "RGBA"); d = ImageDraw.Draw(img, "RGBA")
    d.text((W/2, 1130), "UNSAID STORIES  ·  EP %d" % F3.EP["num"], font=F("Inter-ExtraBold.otf", 38), fill=(255,214,90,255), anchor="mm")
    y = 1260
    for i, ln in enumerate(lines):
        f = F("Inter-ExtraBold.otf", 104)
        tw = d.textlength(ln, font=f); x = (W - tw)/2
        if i == hl:
            d.rounded_rectangle([x-18, y-6, x+tw+18, y+122], 18, fill=(255,214,90,255)); d.text((x, y), ln, font=f, fill=(20,18,14,255))
        else:
            d.text((x, y), ln, font=f, fill=(255,255,255,255), stroke_width=5, stroke_fill=(0,0,0,200))
        y += 146
    d.text((W/2, y + 40), tag, font=F("Inter-SemiBold.otf", 38), fill=(235,235,240,255), anchor="mm")
    img.convert("RGB").save(out)
if __name__ == "__main__":
    cover("ep9", 12.1, ["22 DAYS.", "NO REPLY."], 1, "out/Unsaid_Ep9_Cover.png", "Why did he go silent?")
    cover("ep10", 15.7, ["WRONG", "NUMBER."], 0, "out/Unsaid_Ep10_Cover.png", "A birthday text, a stranger, a friend")
    cover("ep11", 8.0, ["SHE SAID", "“NOTHING.”"], 1, "out/Unsaid_Ep11_Cover.png", "He heard everything")
