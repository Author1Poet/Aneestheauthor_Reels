BLUE=(160,205,255); GOLD=(255,214,120)
EP = dict(
 num=17, slug="Unsaid_Stories_Ep17_First_Day_at_a_New_Job", short="First Day at a New Job",
 tagline="A short story about first-day nerves and a mother's advice",
 cast=dict(dn=("daniyal","DANIYAL",3,("nervous","chest","right"),BLUE), am=("ammi","AMMI",4,("soft","chest","left"),GOLD), ry=("rayyan","RAYYAN",5,("smile","chest","left"),(190,235,170))),
 hook=[[("First",1),("day.",1),("New",0),("job.",0)],[("So",0),("nervous.",1)]],
 quote=["Everyone starts","as a beginner."],
 prog=[("G2",["G3","B3","D4"]),("D3",["F#3","A3","D4"]),("E2",["E3","G3","B3"]),("C3",["G3","C4","E4"])], arp=[0,1,2,1,0,1,2,1], bpm=84,
 shots=[
  dict(n="A", d=4.0, bg=("kitchen",700,4.5), grade="warm", push=.05,
       actors=[dict(k="dn",cx=540,cy=975,k_=1.06,zoom=.05,emo="nervous",look="right")]),
  dict(n="B", d=3.8, bg=("kitchen",700,5), grade="warm",
       actors=[dict(k="am",cx=560,cy=985,k_=1.14,emo="soft",look="left",chg=[(2.6,"smile","left",.5)])]),
  dict(n="C", d=3.4, bg=("kitchen",700,5), grade="warm",
       actors=[dict(k="dn",cx=540,cy=985,k_=1.14,emo="nervous",look="right",chg=[(2.0,"worry","right",.5)])]),
  dict(n="D", d=3.8, bg=("kitchen",700,5), grade="warm",
       actors=[dict(k="am",cx=560,cy=985,k_=1.14,emo="smile",look="left",chg=[(2.6,"laugh","left",.5)])]),
  dict(n="E", d=4.0, bg=("office",600,3), grade="bright", cap=("Nine o'clock sharp.",.2,3.4,190),
       actors=[dict(k="dn",cx=560,cy=1000,k_=.80,walk=(-260,560,.2,2.4),emo="nervous",look="right",side=1)]),
  dict(n="F", d=3.8, bg=("office",600,6), grade="bright",
       actors=[dict(k="ry",cx=540,cy=985,k_=1.14,emo="smile",look="left",chg=[(2.6,"laugh","left",.5)])]),
  dict(n="G", d=4.8, bg=("office",600,3), grade="bright", push=.04,
       actors=[dict(k="dn",cx=300,cy=980,k_=.82,emo="relief",look="right",side=1,chg=[(2.8,"smile","right",.5)]),
               dict(k="ry",cx=800,cy=960,k_=.82,emo="smile",look="left")]),
  dict(n="H", d=4.2, bg=("office",600,3), grade="bright", quote=True, push=.06,
       actors=[dict(k="dn",cx=300,cy=980,k_=.84,emo="smile",look="right",side=1),
               dict(k="ry",cx=800,cy=960,k_=.84,emo="laugh",look="left")]),
  dict(n="END", d=2.4, bg=("office",600,3), grade="warm", end=True),
 ],
 lines=[
  ("B",.3,3.3,"am","Beta, everyone starts as a beginner.","soft"),
  ("C",.3,2.6,"dn","What if I make a mistake?","nervous"),
  ("D",.3,3.4,"am","Then you learn. Now eat first.","smile"),
  ("F",.3,3.6,"ry","Welcome to the team, Daniyal! Lunch is on us.","smile"),
  ("G",.3,2.4,"dn","Thank you. I was so nervous.","relief"),
  ("G",2.6,4.6,"ry","Everyone is, on day one.","smile"),
 ])
EP["sfx"]=[("E",.1,"steps",8),("E",.2,"door"),("F",.2,"chime"),("G",2.6,"ding")]
EP["intensity"]=[("A",.3),("B",.35),("D",.5),("E",.65),("G",.85),("H",.95)]
