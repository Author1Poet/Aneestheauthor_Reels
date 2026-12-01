import wave, numpy as np
import audio as AU
from audio import Mix, SR
import film2 as F2
from film2 import T0, TOTAL, at, LINES

def thump(rng, v=1.0):
    n = int(SR * .12); x = np.arange(n) / SR
    return (np.sin(2 * np.pi * 70 * x) * np.exp(-x / .03) * .6 * v + AU.lp(rng.normal(0, 1, n), 400, 1) * np.exp(-x / .02) * .2).astype(np.float32)

def build(path):
    dur = TOTAL + .5
    m = Mix(dur); rng = np.random.default_rng(31); n = int(SR * dur)
    def seg(a, b, sig, gain=1.0):
        i0, i1 = int(a * SR), min(int(b * SR), len(sig))
        s = np.zeros(n, np.float32); s[i0:i1] = sig[i0:i1]
        f = int(.5 * SR); s[i0:i0 + f] *= np.linspace(0, 1, f); s[i1 - f:i1] *= np.linspace(1, 0, f)
        m.add(0, s[:n], .5, gain)
    rain = AU.rain_bed(dur, .05, .2, 41)
    room = (AU.lp(rng.normal(0, 1, n), 260, 1) * .05).astype(np.float32)
    kit = (AU.lp(rng.normal(0, 1, n), 200, 1) * .05).astype(np.float32)
    siz = (AU.hp(rng.normal(0, 1, n), 2500, 1) * (0.5 + 0.5 * np.sin(np.arange(n) / SR * 3.0)) ** 2 * .035).astype(np.float32)
    bub = (AU.hp(AU.lp(rng.normal(0, 1, n), 900, 2), 300, 1) * (0.5 + 0.5 * np.sin(np.arange(n) / SR * 6.0)) ** 6 * .08).astype(np.float32)
    birds = np.zeros(n, np.float32)
    seg(0, T0["K1"][0] + .3, rain + room)
    seg(T0["K1"][0] - .5, T0["K7"][1] + .3, kit + siz + bub)
    seg(T0["J1"][0] - .2, T0["J3"][1] + .3, room * .8 + kit * .3)
    seg(T0["J4"][0] - .3, T0["J4"][1] + .2, kit + siz * .6)
    off = (AU.lp(rng.normal(0, 1, n), 150, 2) * .07 + AU.bp(rng.normal(0, 1, n), 90, 140) * .03).astype(np.float32)
    seg(T0["I1"][0] - .3, T0["I5"][1] + .3, off)
    street = (AU.lp(rng.normal(0, 1, n), 380, 1) * .06 + AU.bp(rng.normal(0, 1, n), 100, 220) * .04).astype(np.float32)
    seg(T0["P1"][0] - .3, T0["P3"][1] + .3, street)
    seg(T0["H"][0] - .3, T0["END"][1], kit + siz * .8 + bub * .6)
    # heartbeat hook
    t = .3
    while t < 4.2: m.add(t, AU.heartbeat(), .5, .55); t += .9
    # typing / delete in B
    t = at("B", .8)
    while t < at("B", 3.2): m.add(t, AU.key_click(rng, .9), .5, 1); t += rng.uniform(.06, .11)
    m.add(at("B", 4.1), AU.haptic(1), .5, .5)
    t = at("B", 4.2)
    while t < at("B", 5.1): m.add(t, AU.key_click(rng, .8), .5, 1); t += .04
    m.add(at("B", 5.1), AU.swish(.5, rng) * .5, .5, 1)
    # kitchen
    m.add(at("K1", .1), AU.tone(1300, .3, .25, .05, (1, .5)), .5, .8)
    m.add(at("K6", .2), AU.swish(1.2, rng), .5, .9)
    m.add(at("K6", 1.5), AU.tone(900, .25, .3, .05, (1, .4)), .5, 1)
    # CV typing, search typing, apply clicks
    t = at("J1", .2)
    while t < at("J1", 2.2): m.add(t, AU.key_click(rng, 1.0), .5, 1); t += rng.uniform(.05, .11)
    m.add(at("J1", 2.0), AU._seq([(784, 0), (1047, .1)], .22, .12, (1, .2)), .5, 1)
    t = at("J2", 0)
    while t < at("J2", 1.5): m.add(t, AU.key_click(rng, 1.0), .5, 1); t += .08
    for i in range(3):
        tt = at("J2", 1.4 + i * .6)
        m.add(tt, AU.key_click(rng, 1.6), .5, 1)
        m.add(tt + .35, AU._seq([(988, 0), (1319, .09)], .2, .09, (1, .2)), .5, .9)
    m.add(at("J3", 2.7), AU.tone(1400, .4, .25, .07, (1, .5, .2)), .5, 1)
    # footsteps leaving + door
    for k in range(5): m.add(at("J4", 2.0 + k * .27), thump(rng, .8), .5, .9)
    m.add(at("J4", 3.2), AU.tone(160, .25, .4, .04, (1, .5)), .5, 1)
    # office
    for k in range(5): m.add(at("I1", .1 + k * .3), thump(rng, .7), .5, .8)
    m.add(at("I1", 1.7), AU.swish(.4, rng) * .4, .5, 1)
    # offer
    for k in range(3):
        m.add(at("P1", 1.0 + k * .25), AU.haptic(2), .5, .9)
    m.add(at("P1", 1.0), AU.phone_tone("chime"), .5, 1.0)
    m.add(at("P2", .3), AU._seq([(784, 0), (988, .12), (1319, .24), (1568, .36)], .25, .14, (1, .3)), .5, 1)
    for k in range(5): m.add(at("P1", .05 + k * .2), thump(rng, .7), .5, .8)
    for k in range(5): m.add(at("H", .1 + k * .25), thump(rng, .7), .5, .8)
    # score
    def inten(t):
        if t < T0["K1"][0]: return .34
        if t < T0["K5"][1]: return .12
        if t < T0["J1"][0]: return .3
        if t < T0["I1"][0]: return .5
        if t < T0["I5"][1]: return .34
        if t < T0["P2"][0]: return .45
        if t < T0["P3"][0]: return .72
        if t < T0["O4"][0]: return .85
        return .95 if t < T0["Z"][0] else 1.0
    sc = AU.score(dur, inten, [], bpm=66)
    sc.L = AU.reverb(sc.L, .34); sc.R = AU.reverb(sc.R, .34)
    duck = np.ones(m.n, np.float32)
    for (_, a, b, _) in LINES:
        duck[int((a - .2) * SR):int((b + .3) * SR)] *= .6
    m.L += sc.L[:m.n] * .6 * duck; m.R += sc.R[:m.n] * .6 * duck
    out = np.stack([m.L[:n], m.R[:n]], axis=1)
    out = np.tanh(out * 1.4) / 1.4
    fade = np.minimum(1, np.arange(len(out)) / (SR * .4))[:, None] * np.minimum(1, (len(out) - np.arange(len(out))) / (SR * 1.2))[:, None]
    out = out * fade; out = out / (np.abs(out).max() + 1e-6) * .9
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
if __name__ == "__main__":
    import sys; build(sys.argv[1])
