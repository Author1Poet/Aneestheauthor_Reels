import wave, numpy as np
import audio as AU
from audio import Mix, SR
import film as FL
from film import T0, TOTAL, at, LINES

def build(path):
    dur = TOTAL + .5
    m = Mix(dur)
    rng = np.random.default_rng(21)
    n = int(SR * dur)
    # --- ambience: night (0..~17), morning kitchen (17..), office
    def seg(a, b, sig, pan=.5, gain=1.0):
        i0, i1 = int(a * SR), min(int(b * SR), len(sig))
        s = np.zeros(n, np.float32); s[i0:i1] = sig[i0:i1]
        # soft crossfade
        f = int(.5 * SR)
        s[i0:i0 + f] *= np.linspace(0, 1, f); s[i1 - f:i1] *= np.linspace(1, 0, f)
        m.add(0, s[:n], pan, gain)
    rain = AU.rain_bed(dur, .05, .2, 41)
    room = (AU.lp(rng.normal(0, 1, n), 260, 1) * .05).astype(np.float32)
    seg(0, T0["M"][1], rain + room, .5, 1.0)
    # kitchen morning: room tone + soft sizzle + bubbling
    kit = (AU.lp(rng.normal(0, 1, n), 200, 1) * .05).astype(np.float32)
    siz = (AU.hp(rng.normal(0, 1, n), 2500, 1) * (0.5 + 0.5 * np.sin(np.arange(n) / SR * 3.0)) ** 2 * .035).astype(np.float32)
    bub = (AU.hp(AU.lp(rng.normal(0, 1, n), 900, 2), 300, 1) * (0.5 + 0.5 * np.sin(np.arange(n) / SR * 6.0)) ** 6 * .08).astype(np.float32)
    seg(T0["D1"][0] - .5, T0["D6b"][1] + .2, kit + siz + bub, .5, 1.0)
    seg(T0["L"][1] - .3, T0["E3"][0] + .5, (AU.lp(rng.normal(0, 1, n), 240, 1) * .04).astype(np.float32), .5, 1.0)
    seg(T0["E3"][0], T0["E4"][0], kit * .8 + siz * .5, .5, 1.0)
    off = (AU.lp(rng.normal(0, 1, n), 150, 2) * .07 + AU.bp(rng.normal(0, 1, n), 90, 140) * .03).astype(np.float32)
    seg(T0["E4"][0] - .3, T0["F1"][0] + .3, off, .5, 1.0)
    seg(T0["F1"][0] - .3, T0["END"][1], kit + siz * .8 + bub * .6, .5, 1.0)
    # --- phone typing in shot B
    t = at("B", .8)
    while t < at("B", 3.4):
        m.add(t, AU.key_click(rng, .9), .5, 1); t += rng.uniform(.06, .11)
    m.add(at("B", 4.1), AU.haptic(1), .5, .5)
    t = at("B", 4.1)
    while t < at("B", 5.0):
        m.add(t, AU.key_click(rng, .8), .5, 1); t += .04
    m.add(at("B", 5.0), AU.swish(.5, rng) * .5, .5, 1)
    # heartbeat in hook
    t = .3
    while t < 5.0:
        m.add(t, AU.heartbeat(), .5, .55); t += .9
    # --- CV typing (E1)
    t = at("E1", .6)
    while t < at("E1", 3.2):
        m.add(t, AU.key_click(rng, 1.0), .5, 1); t += rng.uniform(.05, .12)
    for k in range(3):
        m.add(at("E1", 1.2 + k * .8), AU._seq([(988, 0), (1319, .08)], .2, .08, (1, .2)), .5, .8)
    m.add(at("E1", 2.6), AU._seq([(784, 0), (1047, .1), (1319, .2)], .22, .12, (1, .2)), .5, 1)
    # --- plates, chutney slide, cup
    m.add(at("D6a", .4), AU.swish(1.2, rng), .5, .9)
    m.add(at("D6a", 1.7), AU.tone(900, .25, .3, .05, (1, .4)), .5, 1)
    m.add(at("E2", 2.5), AU.tone(1400, .4, .25, .07, (1, .5, .2)), .5, 1)
    m.add(at("E2", 2.5), AU.swish(.7, rng), .5, .8)
    # --- phone call
    t = at("F1", .15)
    for k in range(3):
        m.add(t + k * 1.0, AU.phone_tone("chime"), .5, 1.0); m.add(t + k * 1.0, AU.haptic(2), .5, .8)
    m.add(at("F1", 1.65), AU._seq([(784, 0), (988, .12), (1319, .24)], .25, .12, (1, .3)), .5, 1)
    # --- score: sad low -> hopeful
    def intensity(t):
        if t < T0["M"][1]: return .34
        if t < T0["D2"][0]: return .22
        if t < T0["D6a"][0]: return .12   # confession: music pulled back
        if t < T0["L"][0]: return .42
        if t < T0["E4"][0]: return .56
        if t < T0["F1"][0]: return .5
        if t < T0["F3"][1]: return .8
        return 1.0
    dips = []
    for (_, a, b, _) in LINES:
        pass
    sc = AU.score(dur, intensity, dips, bpm=66)
    sc.L = AU.reverb(sc.L, .34); sc.R = AU.reverb(sc.R, .34)
    duck = np.ones(m.n, np.float32)
    for (_, a, b, _) in LINES:
        i0, i1 = int((a - .2) * SR), int((b + .3) * SR)
        duck[i0:i1] *= .6
    gain = .6
    m.L += sc.L[:m.n] * gain * duck
    m.R += sc.R[:m.n] * gain * duck
    out = np.stack([m.L[:n], m.R[:n]], axis=1)
    out = np.tanh(out * 1.4) / 1.4
    fade = np.minimum(1, np.arange(len(out)) / (SR * .4))[:, None] * np.minimum(1, (len(out) - np.arange(len(out))) / (SR * 1.2))[:, None]
    out = out * fade
    out = out / (np.abs(out).max() + 1e-6) * .9
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((out * 32767).astype(np.int16).tobytes())

if __name__ == "__main__":
    import sys
    build(sys.argv[1])
