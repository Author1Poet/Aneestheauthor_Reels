BLUE=(160,205,255); GOLD=(255,214,120)
EP = dict(
 num=14, slug="Unsaid_Stories_Ep14_Who_Says_Sorry_First", short="Who Says Sorry First?",
 tagline="A short story about friendship, pride and saying sorry",
 cast=dict(ry=("rayyan","RAYYAN",3,("sad","chest","phone"),BLUE), dn=("daniyal","DANIYAL",4,("sad","chest","phone"),GOLD)),
 hook=[[("Who",0),("says",0),("sorry",1)],[("first?",1)]],
 quote=["The strongest friend","is the one who says","sorry first."],
 shots=[
  dict(n="A", d=4.0, bg=("bed_night",420,4.5), grade="night", fg=["bed"], push=.05,
       actors=[dict(k="ry",cx=540,cy=960,k_=1.04,zoom=.05,emo="sad",look="phone",typing=True,col=(255,190,150))]),
  dict(n="B", d=5.6, bg=("bed_night",420,14,.30), grade="night",
       screen=("chat",dict(name="Daniyal",status="last seen 1 month ago",av=(60,100,170),
         msgs=[dict(side="out",text="I'm sorry. I was wrong.",t=.4,tag="Delivered"),
               dict(side="in",text="I was waiting for you to say that.",t=2.4),
               dict(side="in",text="I'm sorry too. Coffee?",t=4.0)]))),
  dict(n="C", d=3.6, bg=("desk",540,6), grade="night",
       actors=[dict(k="dn",cx=540,cy=985,k_=1.14,emo="soft",look="phone",chg=[(1.4,"smile","phone",.5)])]),
  dict(n="D", d=4.0, bg=("cafe",520,3), grade="warm", fg=["table"], items=("cup","cup2"), cap=("The next evening",.1,1.8,190),
       actors=[dict(k="ry",cx=800,cy=960,k_=.82,emo="smile",look="left"),
               dict(k="dn",cx=300,cy=980,k_=.82,emo="smile",look="right",walk=(-260,300,.1,1.6),side=1)]),
  dict(n="E", d=4.4, bg=("cafe",520,3), grade="warm", fg=["table"], items=("cup","cup2"), push=.04,
       actors=[dict(k="ry",cx=800,cy=960,k_=.82,emo="soft",look="left"),
               dict(k="dn",cx=300,cy=980,k_=.82,emo="smile",look="right",side=1)]),
  dict(n="H", d=4.6, bg=("cafe",520,3), grade="warm", fg=["table"], items=("cup","cup2"), quote=True, push=.06,
       actors=[dict(k="ry",cx=800,cy=960,k_=.84,emo="laugh",look="left"),
               dict(k="dn",cx=300,cy=980,k_=.84,emo="laugh",look="right",side=1)]),
  dict(n="END", d=2.4, bg=("cafe",520,3), grade="warm", end=True),
 ],
 lines=[
  ("C",.3,2.6,"dn","I missed you, my friend.","soft"),
  ("E",.3,2.8,"ry","Why didn't we do this a month ago?","soft"),
  ("E",2.9,4.2,"dn","Because we're stubborn.","smile"),
  ("H",.3,2.4,"ry","Never again. I'll say sorry first.","laugh"),
 ])
EP["sfx"]=[("A",1.0,"type",1.4),("B",.4,"send"),("B",2.4,"chime"),("B",4.0,"chime"),("D",.2,"steps",5),("D",.1,"door"),("H",1.5,"ding")]
EP["intensity"]=[("A",.3),("C",.4),("D",.6),("E",.7),("H",.95)]
