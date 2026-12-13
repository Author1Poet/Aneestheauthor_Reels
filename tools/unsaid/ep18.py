BLUE=(160,205,255); PINK=(255,170,200)
EP = dict(
 num=18, slug="Unsaid_Stories_Ep18_Scared_of_Public_Speaking", short="Scared of Public Speaking",
 tagline="A short story about stage fright and finding one friendly face",
 cast=dict(sa=("sara","SARA",3,("nervous","chest","down"),PINK), dn=("daniyal","DANIYAL",4,("smile","chest","left"),BLUE)),
 hook=[[("Five",0),("minutes",0),("to",0),("speak.",1)],[("Her",0),("hands",0),("were",0),("shaking.",1)]], hook_size=78,
 quote=["Fear gets quieter","every time you speak."],
 prog=[("F2",["F3","A3","C4"]),("Bb2",["F3","Bb3","D4"]),("C3",["G3","C4","E4"]),("D3",["F3","A3","D4"])], arp=[0,1,2,1,2,0,2,1], bpm=88,
 shots=[
  dict(n="A", d=4.0, bg=("office",600,4.5), grade="bright", push=.05,
       actors=[dict(k="sa",cx=540,cy=975,k_=1.06,zoom=.05,emo="nervous",look="down")]),
  dict(n="B", d=4.0, bg=("office",600,6), grade="bright",
       actors=[dict(k="sa",cx=540,cy=985,k_=1.14,emo="worry",look="right",chg=[(2.6,"hurt","right",.5)])]),
  dict(n="C", d=4.8, bg=("office",300,6), grade="bright", push=.03,
       actors=[dict(k="dn",cx=540,cy=985,k_=1.14,emo="smile",look="left",side=1)]),
  dict(n="D", d=3.0, bg=("office",600,6), grade="bright",
       actors=[dict(k="sa",cx=540,cy=985,k_=1.14,emo="worry",look="right")]),
  dict(n="E", d=4.4, bg=("office",300,6), grade="bright",
       actors=[dict(k="dn",cx=540,cy=985,k_=1.14,emo="soft",look="left",side=1,chg=[(3.4,"smile","left",.5)])]),
  dict(n="F", d=4.6, bg=("office",600,2.4), grade="bright", cap=("On stage.",.1,1.4,190), push=.07,
       actors=[dict(k="sa",cx=540,cy=1000,k_=.95,emo="nervous",look="right",chg=[(1.6,"smile","right",.5)],col=(255,230,190))]),
  dict(n="G", d=3.6, bg=("office",300,6), grade="bright",
       actors=[dict(k="dn",cx=540,cy=985,k_=1.14,emo="laugh",look="left",side=1)]),
  dict(n="H", d=4.6, bg=("office",600,3), grade="bright", quote=True, push=.06,
       actors=[dict(k="sa",cx=300,cy=980,k_=.84,emo="laugh",look="right",side=1),
               dict(k="dn",cx=800,cy=960,k_=.84,emo="laugh",look="left")]),
  dict(n="END", d=2.4, bg=("office",600,3), grade="warm", end=True),
 ],
 lines=[
  ("B",.3,3.8,"sa","I can't do this. Fifty people will be staring at me.","worry"),
  ("C",.3,4.6,"dn","Don't look at fifty people. Find one friendly face and talk to them.","smile"),
  ("D",.3,2.4,"sa","And if I forget my words?","worry"),
  ("E",.3,4.2,"dn","Pause and breathe. Silence feels longer to you than to them.","soft"),
  ("F",1.8,4.4,"sa","Good morning, everyone. Let me tell you a story.","smile"),
  ("G",.3,3.0,"dn","That's it, Sara. Keep going!","laugh"),
  ("H",1.6,3.6,"sa","They're clapping!","laugh"),
 ])
EP["sfx"]=[("A",.5,"heart",3.4),("F",2.2,"swish"),("H",.1,"clap",3.6),("H",3.6,"ding")]
EP["intensity"]=[("A",.3),("C",.4),("E",.5),("F",.75),("H",.95)]
