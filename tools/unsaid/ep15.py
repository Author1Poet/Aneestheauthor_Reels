BLUE=(160,205,255); GOLD=(255,214,120)
EP = dict(
 num=15, slug="Unsaid_Stories_Ep15_Is_It_Too_Late_to_Start_Over", short="Is It Too Late to Start Over?",
 tagline="A short story about starting over at any age",
 cast=dict(ab=("abbu","ABBU",3,("soft","chest","down"),GOLD), hz=("hamza_smart","HAMZA",4,("worry","chest","right"),BLUE)),
 hook=[[("Too",1),("old",1),("to",0)],[("start",0),("over?",1)]],
 quote=["It's never too late","to begin again."],
 prog=[("C3",["E3","G3","C4"]),("G2",["G3","B3","D4"]),("A2",["A3","C4","E4"]),("F2",["F3","A3","C4"])], arp=[0,2,1,2,0,2,1,2], bpm=60,
 shots=[
  dict(n="A", d=4.0, bg=("desk",540,4.5), grade="night", push=.05,
       actors=[dict(k="ab",cx=540,cy=975,k_=1.06,zoom=.05,emo="soft",look="down",typing=True,col=(255,200,140))]),
  dict(n="B", d=3.8, bg=("living",420,6), grade="warm",
       actors=[dict(k="hz",cx=540,cy=985,k_=1.14,emo="worry",look="right")]),
  dict(n="C", d=4.8, bg=("desk",540,6), grade="night", push=.03,
       actors=[dict(k="ab",cx=540,cy=985,k_=1.14,emo="soft",look="left",chg=[(3.8,"smile","left",.5)])]),
  dict(n="D", d=3.4, bg=("living",420,6), grade="warm",
       actors=[dict(k="hz",cx=540,cy=985,k_=1.14,emo="relief",look="right",chg=[(1.2,"smile","right",.5)])]),
  dict(n="E", d=4.0, bg=("desk",540,3), grade="night", fg=["table"], items=("cup",), cap=("Every night, one page.",.2,3.6,190), push=.04,
       actors=[dict(k="ab",cx=540,cy=960,k_=.95,emo="soft",look="down",typing=True,col=(255,200,140))]),
  dict(n="F", d=4.4, bg=("desk",540,14,.30), grade="warm", cap=("One year later",.1,1.8,190),
       screen=("card",dict(name="Publisher",sub="email  ·  just now",head="Your first book\nis published.",body="Congratulations,\nAbbu!",chip="Published",av=(37,99,235)))),
  dict(n="G", d=4.6, bg=("living",320,3), grade="warm", fg=["table"], items=("cup","cup2"), push=.04,
       actors=[dict(k="hz",cx=300,cy=980,k_=.82,emo="smile",look="right",side=1),
               dict(k="ab",cx=800,cy=960,k_=.82,emo="smile",look="left",col=(255,196,130))]),
  dict(n="H", d=4.2, bg=("living",320,3), grade="warm", fg=["table"], items=("cup","cup2"), quote=True, push=.06,
       actors=[dict(k="hz",cx=300,cy=980,k_=.84,emo="laugh",look="right",side=1),
               dict(k="ab",cx=800,cy=960,k_=.84,emo="laugh",look="left")]),
  dict(n="END", d=2.4, bg=("living",320,3), grade="warm", end=True),
 ],
 lines=[
  ("B",.3,3.5,"hz","Abbu, isn't it too late to start writing?","worry"),
  ("C",.3,4.6,"ab","The best time was twenty years ago. The next best is today.","soft"),
  ("D",.3,2.8,"hz","Then I'll be your first reader.","smile"),
  ("G",.3,2.2,"ab","My first book!","smile"),
  ("G",2.4,4.4,"hz","Never too late, Abbu.","smile"),
 ])
EP["sfx"]=[("A",.5,"type",3.0),("E",.3,"type",3.4),("F",.3,"chime"),("F",.35,"buzz"),("G",2.4,"ding")]
EP["intensity"]=[("A",.3),("C",.35),("E",.5),("F",.75),("G",.85),("H",.95)]
