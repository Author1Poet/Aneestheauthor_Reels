BLUE=(160,205,255); GOLD=(255,214,120)
EP = dict(
 num=11, slug="Unsaid_Stories_Ep11_Anything_From_the_Market", short="Anything From the Market?",
 tagline="A short story about love, small gestures and what people don't say",
 cast=dict(ab=("abbu","ABBU",3,("smile","chest","phone"),BLUE), am=("ammi","AMMI",4,("soft","chest","right"),GOLD)),
 hook=[[("She",0),("said",0),("“nothing.”",1)],[("He",0),("heard",0),("everything.",1)]],
 hook_size=80,
 quote=["Love is hearing","what they didn't say."],
 shots=[
  dict(n="A", d=4.0, bg=("market",330,2.6), grade="bright", fg=["ground"], push=.04,
       actors=[dict(k="ab",cx=600,cy=1030,k_=.78,walk=(1250,600,.2,2.4),emo="smile",look="phone",side=-1,col=(255,226,180))]),
  dict(n="B", d=3.8, bg=("market",280,6), grade="bright",
       actors=[dict(k="ab",cx=540,cy=985,k_=1.14,emo="smile",look="phone")]),
  dict(n="C", d=3.8, bg=("kitchen",700,5), grade="warm",
       actors=[dict(k="am",cx=560,cy=985,k_=1.14,emo="soft",look="left",chg=[(2.8,"worry","down",.5)])]),
  dict(n="D", d=4.0, bg=("market",330,6), grade="bright", push=.03,
       actors=[dict(k="ab",cx=540,cy=985,k_=1.14,emo="soft",look="phone",chg=[(2.6,"smile","right",.5)])]),
  dict(n="E", d=4.0, bg=("market",620,3), grade="bright", fg=["ground","flowers"], cap=("Mogra. Her favourite.",.3,3.6,190),
       actors=[dict(k="ab",cx=420,cy=1030,k_=.80,emo="smile",look="right",side=1)]),
  dict(n="F", d=3.6, bg=("kitchen",820,2.2), grade="warm", fg=["ktable"], rays=820, cap=("That evening",.1,1.6,190),
       actors=[dict(k="am",cx=800,cy=950,k_=.80,emo="soft",look="left"),
               dict(k="ab",cx=280,cy=1020,k_=.82,walk=(1250,280,.2,1.7),emo="smile",look="right",side=1)]),
  dict(n="G", d=3.6, bg=("kitchen",700,5), grade="warm",
       actors=[dict(k="am",cx=560,cy=985,k_=1.14,emo="shock",look="left",chg=[(1.2,"smile","left",.5),(2.6,"laugh","left",.5)])]),
  dict(n="H", d=4.6, bg=("kitchen",820,2.2), grade="warm", fg=["ktable"], rays=820, quote=True, push=.06,
       actors=[dict(k="am",cx=800,cy=950,k_=.84,emo="laugh",look="left"),
               dict(k="ab",cx=280,cy=1020,k_=.86,emo="smile",look="right",side=1)]),
  dict(n="END", d=2.4, bg=("kitchen",820,2.2), grade="warm", end=True),
 ],
 lines=[
  ("B",.3,3.5,"ab","I'm at the market. Do you need anything?","smile"),
  ("C",.3,3.0,"am","No, nothing. Just come home safely.","soft"),
  ("D",.3,3.7,"ab","Twenty-five years. I know what “nothing” means.","soft"),
  ("G",.4,2.6,"am","Mogra! You remembered.","shock"),
  ("H",.3,2.8,"ab","You said nothing. I heard everything.","smile"),
 ])
EP["sfx"]=[("A",.2,"steps",8),("B",.1,"chime"),("F",.3,"steps",6),("F",1.8,"door"),("G",2.6,"ding"),("H",1.5,"ding")]
EP["intensity"]=[("A",.4),("C",.25),("D",.35),("E",.6),("F",.6),("G",.8),("H",.95)]
