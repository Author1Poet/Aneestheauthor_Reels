import html, re
from playwright.sync_api import sync_playwright
d="/tmp/claude-0/-home-claude/a278b336-c35c-5d80-b540-23aad7c40f22/scratchpad/w/out/"
txt=open(d+"Unsaid_Ep1-8_Captions_With_GitHub_Links.txt").read()+"\n"+open(d+"Unsaid_Ep9-14_Captions_With_GitHub_Links.txt").read()+"\n"+open(d+"Unsaid_Ep15-17_Captions_With_GitHub_Links.txt").read().split("EPISODE 16")[0]+"\n"+open(d+"Unsaid_Ep16-18_Captions_With_GitHub_Links.txt").read()
blocks=re.split(r"(?m)^EPISODE (\d+)\n",txt)
eps=[(int(blocks[i]),blocks[i+1].strip()) for i in range(1,len(blocks),2)]
eps.sort()
def esc(s):
    s=html.escape(s)
    return re.sub(r"(https://[^\s<]+)",r'<a href="\1">\1</a>',s)
h='''<html><head><meta charset="utf-8"><style>
body{font-family:Inter,Helvetica,Arial,sans-serif;color:#1a1a1f;font-size:11.5pt;line-height:1.5}
h1{font-size:22pt;margin:0 0 4pt}h2{font-size:14pt;color:#7a4a00;margin:0 0 6pt}
.sub{color:#555;margin-bottom:16pt}.ep{page-break-inside:avoid;border:1px solid #e3ddd0;border-radius:10px;padding:12pt 14pt;margin:0 0 12pt;background:#fffdf8}
.t{font-weight:700;font-size:12.5pt;margin-bottom:6pt}.l{font-size:9.5pt;word-break:break-all;color:#0b5cad;margin-bottom:6pt}
p{margin:4pt 0}.h{color:#0b5cad}
</style></head><body><h1>Unsaid Stories: Captions Ep 1 to 18</h1>
<div class="sub">Ready to paste. Each caption: headline, quick answer, series and creator line, comment prompt, hashtags, GitHub video link. All videos: <a href="https://github.com/Author1Poet/Aneestheauthor_Reels/tree/main/reels/unsaid">github.com/Author1Poet/Aneestheauthor_Reels</a></div>'''
for n,b in eps:
    lines=[l for l in b.split("\n")]
    h+=f'<div class="ep"><h2>Episode {n}</h2>'
    for i,l in enumerate(lines):
        if not l.strip(): continue
        if i==0: h+=f'<div class="t">{esc(l)}</div>'
        elif l.startswith("Video on GitHub"): h+=f'<div class="l">{esc(l)}</div>'
        elif l.startswith("#"): h+=f'<p class="h">{esc(l)}</p>'
        else: h+=f'<p>{esc(l)}</p>'
    h+='</div>'
h+='</body></html>'
open(d+"caps.html","w").write(h)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.goto("file://"+d+"caps.html"); pg.pdf(path=d+"Unsaid_Ep1-18_Captions.pdf",format="A4",margin={"top":"18mm","bottom":"18mm","left":"16mm","right":"16mm"},print_background=True); b.close()
print(len(eps))
