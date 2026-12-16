import dupcheck as D, importlib, sys
P={19:("Daniyal is stuck on code for three days too proud to ask and Hamza helps find a missing bracket",{"ask-for-help"}),
20:("Sara keeps covering shifts and Zoya teaches her to say a kind no",{"saying-no"}),
21:("Noor has no money for an Eid gift so she gives Ammi a hand drawn card",{"handmade-gift"})}
reg=sys.argv[1]=="register"
for n,(p,t) in P.items():
    EP=importlib.import_module(f"ep{n}").EP
    pr=D.check(EP,p,t,EP["short"]); print(n,EP["short"],"->",pr or "PASS")
    if reg and not pr: D.register(EP,f"U{n}",p,t,EP["short"])
