import sys, wave, numpy as np
import audio as AU
from audio import Mix, SR
import film3 as F3

AMB = {"cafe": "cafe", "bed_night": "room", "living": "room", "kitchen": "kit", "street": "street", "market": "street", "desk": "room", "office": "room"}
def thump(rng, v=1.0):
    n = int(SR * .12); x = np.arange(n) / SR
    return (np.sin(2 * np.pi * 70 * x) * np.exp(-x / .03) * .6 * v + AU.lp(rng.normal(0, 1, n), 400, 1) * np.exp(-x / .02) * .2).astype(np.float32)

def build(path, score=True, beds_on=True):
    EP = F3.EP; T0 = F3.T0; TOTAL = F3.TOTAL
    dur = TOTAL + .5; m = Mix(dur); rng = np.random.default_rng(31); n = int(SR * dur)
    def bed(kind):
        if kind == "cafe":
            mur = AU.bp(rng.normal(0, 1, n), 200, 900) * (0.6 + 0.4 * np.sin(np.arange(n) / SR * .6)) * .04
            return mur.astype(np.float32)
        if kind == "kit": return (AU.lp(rng.normal(0, 1, n), 200, 1) * .05 + AU.hp(rng.normal(0, 1, n), 2500, 1) * (0.5 + 0.5 * np.sin(np.arange(n) / SR * 3.0)) ** 2 * .03).astype(np.float32)
        if kind == "street": return (AU.lp(rng.normal(0, 1, n), 380, 1) * .07 + AU.bp(rng.normal(0, 1, n), 100, 220) * .04).astype(np.float32)
        return (AU.lp(rng.normal(0, 1, n), 260, 1) * .05).astype(np.float32)
    beds = {}
    def seg(a, b, sig):
        i0, i1 = int(a * SR), min(int(b * SR), n)
        s = np.zeros(n, np.float32); s[i0:i1] = sig[i0:i1]
        f = min(int(.5 * SR), (i1 - i0) // 2); s[i0:i0 + f] *= np.linspace(0, 1, f); s[i1 - f:i1] *= np.linspace(1, 0, f)
        m.add(0, s, .5, 1.0)
    # merge consecutive shots with same ambience
    runs = []
    for s in EP["shots"]:
        k = AMB[s["bg"][0]]; a, b = T0[s["n"]]
        if runs and runs[-1][0] == k and abs(runs[-1][2] - a) < 1e-6: runs[-1][2] = b
        else: runs.append([k, a, b])
    for k, a, b in runs:
        if beds_on: beds.setdefault(k, bed(k)); seg(max(0, a - .3), b + .3, beds[k])
    # sfx from spec
    for (sh, off, kind, *arg) in EP.get("sfx", []):
        t = T0[sh][0] + off
        if kind == "buzz": m.add(t, AU.haptic(2), .5, 1.0)
        elif kind == "chime": m.add(t, AU.phone_tone("chime"), .5, 1.0)
        elif kind == "send": m.add(t, AU.send_whoosh(), .5, .9)
        elif kind == "type":
            tt = t
            while tt < t + arg[0]: m.add(tt, AU.key_click(rng, .9), .5, 1); tt += rng.uniform(.05, .11)
        elif kind == "steps":
            for k in range(arg[0]): m.add(t + k * .27, thump(rng, .8), .5, .9)
        elif kind == "door": m.add(t, AU.tone(1300, .35, .25, .05, (1, .5)), .5, .8)
        elif kind == "ding": m.add(t, AU._seq([(784, 0), (988, .12), (1319, .24)], .22, .14, (1, .3)), .5, 1)
        elif kind == "heart":
            tt = t
            while tt < t + arg[0]: m.add(tt, AU.heartbeat(), .5, .55); tt += .9
        elif kind == "clap":
            L = int(arg[0] * SR); sig = np.zeros(L, np.float32)
            for _ in range(int(arg[0] * 55)):
                p = int(rng.uniform(0, L - 900)); k = int(rng.uniform(300, 800)); env = np.exp(-np.arange(k) / (k / 5.0))
                sig[p:p + k] += (AU.hp(rng.normal(0, 1, k), 1500, 1) * env * rng.uniform(.15, .5)).astype(np.float32)
            sig *= np.minimum(1, np.arange(L) / (SR * .3)) * np.minimum(1, (L - np.arange(L)) / (SR * .8)); m.add(t, sig, .5, .8)
        elif kind == "swish": m.add(t, AU.swish(.5, rng) * .5, .5, 1)
    inten = EP["intensity"]  # list of (shot, level)
    def lvl(t):
        v = inten[0][1]
        for sh, l in inten:
            if T0[sh][0] <= t: v = l
        return v
    if EP.get("prog"): AU.PROG = EP["prog"]
    if EP.get("arp"): AU.ARP = EP["arp"]
    sc = AU.score(dur, lvl, [], bpm=EP.get("bpm", 66))
    sc.L = AU.reverb(sc.L, .34); sc.R = AU.reverb(sc.R, .34)
    duck = np.ones(m.n, np.float32)
    for (_, a, b, *_r) in F3.LINES: duck[int((a - .2) * SR):int((b + .3) * SR)] *= .6
    if score:
        m.L += sc.L[:m.n] * .6 * duck; m.R += sc.R[:m.n] * .6 * duck
    out = np.stack([m.L[:n], m.R[:n]], axis=1); out = np.tanh(out * 1.4) / 1.4
    fade = np.minimum(1, np.arange(len(out)) / (SR * .4))[:, None] * np.minimum(1, (len(out) - np.arange(len(out))) / (SR * 1.2))[:, None]
    out = out * fade; out = out / (np.abs(out).max() + 1e-6) * .9
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
if __name__ == "__main__":
    F3.load(sys.argv[1]); build(sys.argv[2], sys.argv[3]!='0' if len(sys.argv)>3 else True, sys.argv[4]!='0' if len(sys.argv)>4 else True)
