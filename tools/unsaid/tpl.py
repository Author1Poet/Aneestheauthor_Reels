BLUE=(160,205,255); GOLD=(255,214,120); PINK=(255,170,200)
def make(num, slug, short, tagline, scene, cast, hook, hook_size, quote, prog, arp, bpm, L, cap, cap_y=190, grade="bright", sfx_extra=None):
    """cast=(a,b) tuples as in film3; L = 6 lines [(emo,text)...] for shots B..G; a speaks B,D,F; b speaks C,E,G.
    cap=(text,start,end) overlay on shot F. Emotions: a-lines carry emo, plus look tuples."""
    (ka,va),(kb,vb)=cast
    a=ka; b=kb
    d=[round(max(3.2,0.062*len(L[i][1])+1.0),1) for i in range(6)]; d[4]=round(1.8+0.062*len(L[4][1])+0.9,1)
    sh=[]
    sh.append(dict(n="A",d=4.0,bg=(scene,600,4.5),grade=grade,push=.05,actors=[dict(k=a,cx=540,cy=975,k_=1.06,zoom=.05,emo=L[0][0],look="down")]))
    sh.append(dict(n="B",d=d[0],bg=(scene,600,6),grade=grade,actors=[dict(k=a,cx=540,cy=985,k_=1.14,emo=L[0][0],look="right",chg=[(d[0]-1.4,L[1][0] if L[1][0] in("hurt","sad","worry") else "soft","right",.5)])]))
    sh.append(dict(n="C",d=d[1],bg=(scene,300,6),grade=grade,push=.03,actors=[dict(k=b,cx=540,cy=985,k_=1.14,emo=L[1][0],look="left",side=1)]))
    sh.append(dict(n="D",d=d[2],bg=(scene,600,6),grade=grade,actors=[dict(k=a,cx=540,cy=985,k_=1.14,emo=L[2][0],look="right")]))
    sh.append(dict(n="E",d=d[3],bg=(scene,300,6),grade=grade,actors=[dict(k=b,cx=540,cy=985,k_=1.14,emo=L[3][0],look="left",side=1)]))
    sh.append(dict(n="F",d=d[4],bg=(scene,600,2.4),grade=grade,cap=(cap[0],cap[1],cap[2],cap_y),push=.07,actors=[dict(k=a,cx=540,cy=1000,k_=.95,emo=L[4][0],look="right",chg=[(1.8,"smile","right",.5)],col=(255,230,190))]))
    sh.append(dict(n="G",d=d[5],bg=(scene,300,6),grade=grade,actors=[dict(k=b,cx=540,cy=985,k_=1.14,emo=L[5][0],look="left",side=1)]))
    sh.append(dict(n="H",d=4.6,bg=(scene,600,3),grade=grade,quote=True,push=.06,actors=[dict(k=a,cx=300,cy=980,k_=.84,emo="laugh",look="right",side=1),dict(k=b,cx=800,cy=960,k_=.84,emo="laugh",look="left")]))
    sh.append(dict(n="END",d=2.4,bg=(scene,600,3),grade="warm",end=True))
    names=["B","C","D","E","F","G"]; spk=[a,b,a,b,a,b]; t0=[.3,.3,.3,.3,1.8,.3]
    dur={"B":d[0],"C":d[1],"D":d[2],"E":d[3],"F":d[4],"G":d[5]}
    lines=[(n,t0[i],dur[n]-.25,spk[i],L[i][1],L[i][0]) for i,n in enumerate(names)]
    ep=dict(num=num,slug=slug,short=short,tagline=tagline,cast=dict([(ka,va),(kb,vb)]),hook=hook,hook_size=hook_size,quote=quote,prog=prog,arp=arp,bpm=bpm,shots=sh,lines=lines)
    ep["sfx"]=[("A",.5,"heart",3.4),("F",1.9,"swish"),("H",.1,"ding",3.6)]+(sfx_extra or [])
    ep["intensity"]=[("A",.3),("C",.4),("E",.5),("F",.75),("H",.95)]
    return ep
