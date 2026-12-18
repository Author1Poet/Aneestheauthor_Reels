import re,os,glob,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import seo,seo2,seo3,seo4,seo5,seo6,seo7
R="/home/claude/ar/"; B="https://github.com/Author1Poet/Aneestheauthor_Reels/blob/main/reels/unsaid/"
src=""
for f in ["Unsaid_Ep1-8_Captions_With_GitHub_Links.txt","Unsaid_Ep9-14_Captions_With_GitHub_Links.txt","Unsaid_Ep16-18_Captions_With_GitHub_Links.txt","Unsaid_Ep19-21_Captions_With_GitHub_Links.txt","Unsaid_Ep22-24_Captions_With_GitHub_Links.txt"]:
    src+="\n"+open(R+"docs/unsaid_seo/"+f).read()
src+="\n"+open(R+"docs/unsaid_seo/superseded/Unsaid_Ep15-17_Captions_With_GitHub_Links.txt").read().split("EPISODE 16")[0]
bl=re.split(r"(?m)^EPISODE (\d+)\n",src)
old={int(bl[i]):bl[i+1] for i in range(1,len(bl),2)}
vids=os.listdir(R+"reels/unsaid")
out=[]
for n in range(1,25):
    b=old[n].strip().split("\n"); head=b[0].strip()
    q=[l for l in b if l.startswith("Quick answer:")][0][len("Quick answer: "):]
    prompt=[l for l in b if l.startswith("💬")][0]
    D=seo.D[n]; slug=None
    cand=sorted(v for v in vids if re.match(rf"Unsaid_Stories_Ep{n}_",v) and "WithCover" in v and "v2" not in v)
    links=[]
    for v in cand:
        kind="Ready for your trending audio (no music)" if "Trending" in v else "With original music"
        links.append(f"🎬 {kind}: {B}{v}")
    about=re.split(r"(?<=[.!?])\s+",D["about"]); about=" ".join(about[:2])
    qa=D["qa"][:2]
    kw=[k for k in D["kw"] if k not in("unsaid stories","aneestheauthor")][:6]
    tags=[]
    for t in ["#UnsaidStories","#AnimatedShortStory"]+D["tags"]+["#AneesTheAuthor"]:
        if t.lower() not in [x.lower() for x in tags] and t not in("#Reels",): tags.append(t)
    tags=tags[:8]
    cap=f"""{head}

✅ Short answer: {q}

📖 The story: {about}

❓ {qa[0][0]} {qa[0][1]}
❓ {qa[1][0]} {qa[1][1]}

👀 On screen: {D['alt']}

🔎 Topics: {', '.join(kw)}

{prompt}
🔖 Save this for the day you need it, send it to someone who should see it, and follow @aneestheauthor for a new Unsaid Stories episode.

{' '.join(tags)}"""
    out.append((n,head,cap,links))
txt="UNSAID STORIES - OPTIMIZED CAPTIONS, EP 1 TO 24\nEvery caption starts with the headline, then answer-first text (AEO), story entities (GEO), Q&A, on-screen description (visual search), topics (LLMO) and a short hashtag set.\nAll videos: https://github.com/Author1Poet/Aneestheauthor_Reels/tree/main/reels/unsaid\n\n"
for n,h,c,l in out: txt+=f"EPISODE {n}\n{c}\n"+"\n".join(l)+"\n\n"
open("out/Unsaid_Ep1-24_Captions_Optimized.txt","w").write(txt)
import html
def esc(s):
    s=html.escape(s); return re.sub(r"(https://[^\s<]+)",r'<a href="\1">\1</a>',s)
h='''<html><head><meta charset="utf-8"><style>
body{font-family:Inter,Helvetica,Arial,sans-serif;color:#1a1a1f;font-size:10.5pt;line-height:1.45}
h1{font-size:21pt;margin:0 0 4pt}h2{font-size:13pt;color:#7a4a00;margin:0 0 6pt}.sub{color:#555;margin-bottom:14pt;font-size:10pt}
.ep{page-break-inside:avoid;border:1px solid #e3ddd0;border-radius:10px;padding:11pt 13pt;margin:0 0 11pt;background:#fffdf8}
.t{font-weight:700;font-size:12pt;margin-bottom:6pt}p{margin:4pt 0}.l{font-size:8.5pt;word-break:break-all;color:#0b5cad}.h{color:#0b5cad}
</style></head><body><h1>Unsaid Stories: Optimized Captions, Ep 1 to 24</h1>
<div class="sub">Headline first, then answer-first text, story summary, Q&amp;A, on-screen description, topics, comment prompt and hashtags. GitHub video links under each caption.</div>'''
for n,hd,c,l in out:
    parts=c.split("\n\n"); h+=f'<div class="ep"><h2>Episode {n}</h2><div class="t">{esc(parts[0])}</div>'
    for p in parts[1:]:
        cls="h" if p.startswith("#") else ""
        h+=f'<p class="{cls}">'+esc(p).replace("\n","<br>")+"</p>"
    for x in l: h+=f'<div class="l">{esc(x)}</div>'
    h+="</div>"
open("out/caps2.html","w").write(h+"</body></html>")
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(); pg.set_content(h+"</body></html>")
    pg.pdf(path="out/Unsaid_Ep1-24_Captions_Optimized.pdf",format="A4",margin=dict(top="16mm",bottom="16mm",left="14mm",right="14mm"),print_background=True); br.close()
print(out[8][2]); print(len(out))
