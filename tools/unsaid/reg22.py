import dupcheck as D, importlib, sys
P={22:("Rayyan finds an old best friend's number after six years and texts hello",{"old-friend"}),
23:("Zoya scrolls social media and feels behind and Sara reminds her of her progress",{"social-comparison"}),
24:("Hamza chooses between a safe bank job and building games and Abbu supports him",{"career-choice"})}
reg=sys.argv[1]=="register"
for n,(p,t) in P.items():
    EP=importlib.import_module(f"ep{n}").EP
    pr=D.check(EP,p,t,EP["short"]); print(n,EP["short"],"->",pr or "PASS")
    if reg and not pr: D.register(EP,f"U{n}",p,t,EP["short"])
