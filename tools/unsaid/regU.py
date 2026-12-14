import dupcheck as D, importlib, sys
P={1:("Hamza gives Ammi his first salary and she chooses new glasses",{"first-salary"}),
2:("Zoya is lost in a new city and Uncle Javed walks her to the hostel",{"lost-new-city"}),
3:("Sara asks Nani why her biryani tastes different and Nani teaches patience",{"grandma-recipe"}),
4:("Daniyal feels jealous when his little sister Noor wins a trophy but she credits him",{"sibling-jealousy"}),
5:("Noor studies at 2 AM and Ammi brings chai and tells her to sleep",{"burnout-rest"}),
6:("Aunty Nasreen brings halwa to lonely new neighbour Rayyan and invites him to dinner",{"new-neighbour"}),
7:("Noor's report is credited to someone else and Hamza tells the manager",{"unnoticed-work"}),
8:("Hamza thanks his old teacher Sir Ahmed in a cafe fifteen years later",{"thank-teacher"})}
reg=sys.argv[1]=="register"
bad=0
for n,(p,t) in P.items():
    EP=importlib.import_module(f"ep{n}").EP
    pr=D.check(EP,p,t,EP["short"])
    print(n,EP["short"],"->",pr or "PASS"); bad+=bool(pr)
    if reg and not pr: D.register(EP,f"U{n}",p,t,EP["short"])
