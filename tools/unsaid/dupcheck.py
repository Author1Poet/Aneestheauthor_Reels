"""Duplicate guard for Unsaid Stories. Blocks a new episode if its title, quote, premise tags, dialogue or story
premise overlaps anything already made (Season 2 'Seen Just Now', Unsaid Ep 5, Ep 9+).
Usage:  python3 dupcheck.py check ep16 ep17 ...   |  python3 dupcheck.py selftest  |  python3 dupcheck.py register epNN"""
import json, re, sys, glob, difflib, importlib, os
HERE = os.path.dirname(os.path.abspath(__file__)); REG = os.path.join(HERE, "dupcheck_registry.json")
STOP = set("the a an and or but to of in on at for with is are was were be been it its this that i you he she we they my your his her our their me him them do does did not no so as by from have has had will would can could just then than if what when who how why there here up out about into over".split())
def words(s): return [w for w in re.findall(r"[a-z0-9']+", s.lower())]
def content(s): return {w for w in words(s) if w not in STOP and len(w) > 2}
def strs(o, acc):
    if isinstance(o, dict):
        for v in o.values(): strs(v, acc)
    elif isinstance(o, list):
        for v in o: strs(v, acc)
    elif isinstance(o, str): acc.append(o)
# premise registry (manual, one line per story) - tags are the hard-block vocabulary
BASE = {
 "S2-1": ("Ammi waits anxiously while Hamza drives home in the rain", {"mother-worry-drive"}),
 "S2-2": ("Sara notices Noor says she is fine three times and checks on her", {"check-on-friend","im-fine"}),
 "S2-3": ("Abbu sends fees money and signs every message with his name", {"fees-sacrifice"}),
 "S2-4": ("Zoya surprises Daniyal on his birthday outside his window", {"birthday-surprise"}),
 "S2-5": ("Hamza loses his job and tells Ammi", {"job-loss"}),
 "S2-6": ("Sara misses that Zoya is leaving for Dubai", {"friend-leaving-unnoticed"}),
 "S2-7": ("Sara texts her late father's old number and Rayyan replies", {"wrong-number","birthday-text"}),
 "S2-8": ("Abbu asks Ammi if she needs anything from the market", {"market-gesture","unsaid-needs"}),
 "S2-9": ("Noor and Daniyal meet after he went silent for 22 days", {"ghosting-silence"}),
 "U5": ("Hamza loses his job, goes home and later gets a new job offer; Ammi already knew", {"job-loss","job-offer"}),
 "U9": ("Noor waits 22 days, Daniyal explains his father had surgery", {"ghosting-silence"}),
 "U10": ("Sara texts the wrong number on her mother's birthday and meets Rayyan", {"wrong-number","birthday-text"}),
 "U11": ("Abbu asks Ammi at the market and buys mogra flowers", {"market-gesture","unsaid-needs"}),
 "U12": ("Hamza fails an exam and Abbu supports him", {"failure-exam"}),
 "U13": ("Zoya is homesick at night and Ammi comforts her", {"homesick"}),
 "U14": ("Rayyan apologises first to Daniyal after a month", {"apology-friend"}),
 "U15": ("Abbu starts writing a book late in life", {"late-start-writing"}),
 "U16old": ("Sara checks on Noor who said I'm fine twice", {"check-on-friend","im-fine"}),
 "U17old": ("Daniyal is nervous on his first day at a new job", {"first-day-job"}),
}
def load_history():
    H = []  # (id, kind, text)
    for f in sorted(glob.glob(os.path.join(HERE, "ep[0-9]*.json"))):
        d = json.load(open(f)); a = []; strs(d.get("hook"), a); strs(d.get("beats"), a); strs(d.get("closer"), a); strs(d.get("lock"), a)
        for t in a:
            if len(t) > 8: H.append(("S2-" + re.findall(r"\d+", os.path.basename(f))[0], "line", t))
    try:
        import film2
        for l in film2.LINES: H.append(("U5", "line", l[3]))
    except Exception: pass
    for f in sorted(glob.glob(os.path.join(HERE, "old", "*.py"))) + [p for p in sorted(glob.glob(os.path.join(HERE, "ep[0-9]*.py")))]:
        pass
    reg = json.load(open(REG)) if os.path.exists(REG) else {}
    for k, v in reg.items():
        for t in v["lines"]: H.append((k, "line", t))
        for t in v.get("quote", []): H.append((k, "quote", " ".join(v["quote"]))); break
        H.append((k, "title", v["title"]))
    return H, reg
def spec_text(modname, path=None):
    import importlib.util
    if path:
        spec = importlib.util.spec_from_file_location(modname, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    else: m = importlib.import_module(modname)
    return m.EP
def sim(a, b): return difflib.SequenceMatcher(None, " ".join(words(a)), " ".join(words(b))).ratio()
def ngram_hit(a, b, n=5):
    wa, wb = words(a), words(b)
    ga = {tuple(wa[i:i+n]) for i in range(len(wa)-n+1)}; gb = {tuple(wb[i:i+n]) for i in range(len(wb)-n+1)}
    return bool(ga & gb)
def check(EP, premise, tags, title, ignore=()):
    H, reg = load_history(); problems = []
    tags = set(tags)
    allp = dict(BASE); allp.update({k: (v["premise"], set(v["tags"])) for k, v in reg.items()})
    for k, (p, t) in allp.items():
        if k in ignore: continue
        if tags & t: problems.append(f"theme tag overlap with {k}: {sorted(tags & t)}")
        a, b = content(premise), content(p)
        j = len(a & b) / max(1, len(a | b))
        if j >= 0.30: problems.append(f"premise too similar to {k} (word overlap {j:.2f}): {p}")
    qs = " ".join(EP["quote"]); lines = [l[4] for l in EP["lines"]] if EP["lines"] and len(EP["lines"][0]) > 4 else []
    mine = [("title", title), ("quote", qs)] + [("line", l[4]) for l in EP["lines"]] + [("hook", " ".join(w for ln in EP["hook"] for w, _ in ln))]
    for kind, t in mine:
        for (hid, hk, ht) in H:
            if hid in ignore: continue
            r = sim(t, ht)
            if (hk == kind or kind in ("line", "hook")) and r >= 0.70: problems.append(f"{kind} too similar to {hid} {hk} ({r:.2f}): '{t}' ~ '{ht}'")
            elif kind in ("line", "quote") and hk in ("line", "quote") and ngram_hit(t, ht, 5): problems.append(f"5-word phrase reused from {hid}: '{t}' ~ '{ht}'")
    return problems
def register(EP, eid, premise, tags, title):
    reg = json.load(open(REG)) if os.path.exists(REG) else {}
    reg[eid] = dict(title=title, premise=premise, tags=sorted(tags), quote=EP["quote"], lines=[l[4] for l in EP["lines"]])
    json.dump(reg, open(REG, "w"), indent=1, ensure_ascii=False)
if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "selftest":
        # old episodes against Season 2 only: shows the repeats that slipped through
        for ep, base in (("ep9","S2-9"),("ep10","S2-7"),("ep11","S2-8"),("ep16","S2-2")):
            f = os.path.join(HERE, "old", "ep16_old.py") if ep == "ep16" else None
            EP = spec_text(ep, f); import seo
            prem = {"ep9": BASE["U9"][0], "ep10": BASE["U10"][0], "ep11": BASE["U11"][0], "ep16": BASE["U16old"][0]}[ep]
            tg = {"ep9": BASE["U9"][1], "ep10": BASE["U10"][1], "ep11": BASE["U11"][1], "ep16": BASE["U16old"][1]}[ep]
            ign = {"U9","U10","U11","U16old","U17old"}
            print(ep, "->", check(EP, prem, tg, EP["short"], ignore=ign) or "no duplicate found")
