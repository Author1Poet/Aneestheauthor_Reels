import json, sys, importlib
import film3 as F3
GH="https://github.com/Author1Poet/Aneestheauthor_Reels"
D = {
9: dict(
 title="Why Did He Stop Replying for 22 Days? | Unsaid Stories Ep 9",
 about="Noor sends one message and gets no reply for 22 days. When Daniyal finally appears at the café, he explains that his father had heart surgery that week and he froze. The story ends with honesty, forgiveness and a family thank-you.",
 theme="silence, ghosting, fear of looking weak, family illness, forgiveness",
 qa=[("Why did he stop replying for 22 days?","In this story, Daniyal's father had heart surgery that week and Daniyal froze, afraid of being seen as weak. Silence was fear, not rejection."),
     ("Does silence always mean someone has stopped caring?","No. Silence can mean someone is overwhelmed, grieving or afraid. The kindest next step is one honest message asking if they are okay."),
     ("What should you do if someone goes quiet on you?","Send one clear, caring message, give them time, and ask directly when you meet. Noor did exactly this and it led to the truth.")],
 ig="22 days. One message. No reply.\n\nWhy do people go silent when life gets heavy? In Unsaid Stories Ep 9, Noor finally gets her answer: Daniyal's father had heart surgery that week, and he froze.\n\nSilence isn't always goodbye. Sometimes it's someone fighting a hard day.\n\nIf you've ever been the one who went quiet, or the one who waited, send that one message today.",
 hooks=["He ignored her for 22 days. The reason is not what you think.","One message. 22 days. Then he walked into the café.","Silence isn't always goodbye."],
 pin="Have you ever gone silent because life got too heavy, or waited for someone who did? Tell me in one line. And who needs your one honest message today?",
 yt_desc="Why did he stop replying for 22 days? In this short animated story, Noor waits for a reply that never comes, until Daniyal explains that his father had heart surgery that week. A short story about silence, fear and honest communication.\n\nKey takeaway: silence is not always rejection; one honest message can repair a lot.",
 kw=["why did he stop replying","ghosting reason","silence in relationships","22 days no reply","short animated story","family illness","forgiveness story","urdu english short story","unsaid stories","aneestheauthor"],
 tags=["#UnsaidStories","#ShortStory","#SilenceIsNotGoodbye","#Ghosting","#AnimatedStory","#Reels","#AneesTheAuthor"],
 cover="Cover: Noor, shocked, in a café at night with the words '22 DAYS. NO REPLY.'",
 alt="Animated young woman in a teal hijab looks up in surprise inside a dim café with the text 22 days no reply.",
 chars=[("Noor","young woman who sent the unanswered message; patient and honest"),("Daniyal","young man in glasses and tie whose father had heart surgery")]),
10: dict(
 title="She Texted the Wrong Number on Her Mother's Birthday | Unsaid Stories Ep 10",
 about="Sara sends a birthday message to her mother's old number and it reaches a stranger, Rayyan, whose own birthday nobody remembered. A kind reply turns into a friendship, and a year later they celebrate together.",
 theme="wrong number text, loneliness, birthdays, kindness of strangers, new friendships",
 qa=[("What happens when you text the wrong number?","In this story, Sara's birthday message reached Rayyan, who was alone on his own birthday. A kind reply started a friendship."),
     ("Can a wrong number text lead to friendship?","It can, when both people reply with kindness instead of ignoring or blocking. Sara apologised, Rayyan thanked her, and that was the start."),
     ("How do you reply to a wrong number message politely?","Say it is the wrong number, thank them for the kind words, and wish them well. One friendly line can change someone's day.")],
 ig="She texted the wrong number.\n\nA birthday message meant for Ammi landed with a stranger who had no one to wish him that day. Unsaid Stories Ep 10: the best wrong number of his life.\n\nSometimes the wrong number leads you to the right person.\n\nSend one kind message today. You never know whose day it saves.",
 hooks=["She texted the wrong number. He needed it most.","Nobody remembered his birthday. Then a stranger did.","Sometimes the wrong number leads you to the right person."],
 pin="Have you ever received a wrong-number message that made your day? Tell me the story in one line.",
 yt_desc="What happens when you text the wrong number? Sara's birthday message for her mother reaches Rayyan, a stranger celebrating alone. A short animated story about kindness, loneliness and unexpected friendship.\n\nKey takeaway: a kind reply to a stranger can change a day, and sometimes a life.",
 kw=["wrong number text story","birthday wrong number","kindness of strangers","new friendship story","short animated story","lonely birthday","heartwarming short story","unsaid stories","aneestheauthor"],
 tags=["#UnsaidStories","#WrongNumber","#KindnessMatters","#ShortStory","#AnimatedStory","#Reels","#AneesTheAuthor"],
 cover="Cover: Sara, shocked, phone in hand in a purple bedroom with the words 'WRONG NUMBER.'",
 alt="Animated young woman with long brown hair looks at her phone in surprise in a purple bedroom with the text wrong number.",
 chars=[("Sara","young woman with long brown hair who texts the wrong number"),("Rayyan","young man in a red beanie, alone on his birthday")]),
11: dict(
 title="She Said 'Nothing.' He Heard Everything | Unsaid Stories Ep 11",
 about="Abbu calls Ammi from the market and asks if she needs anything. She says nothing, but after 25 years he knows what that means and brings home her favourite mogra flowers.",
 theme="long marriage, small gestures, what people do not say, love language, parents",
 qa=[("What does it mean when someone says 'nothing' but wants something?","Often it means they do not want to trouble you. Paying attention to small habits, like Ammi's love of mogra, shows what they did not say."),
     ("What are small gestures of love in a long marriage?","Remembering a favourite flower, bringing it home unasked, and listening for what is left unsaid."),
     ("How do you show love without big gifts?","Notice what they like and do one small thing without being asked. Abbu's flowers cost little and meant everything.")],
 ig="She said \"nothing.\" He heard everything.\n\nAbbu is at the market. Ammi says she needs nothing. After 25 years, he knows better. Unsaid Stories Ep 11.\n\nLove is hearing what they didn't say.\n\nTag someone who shows love in small ways.",
 hooks=["She said nothing. After 25 years, he knew what that meant.","Anything from the market? 'No, nothing.' He still brought flowers.","Love is hearing what they didn't say."],
 pin="What small thing does someone in your family always notice about you without being told? Share it in one line.",
 yt_desc="What does it mean when someone says 'nothing' but wants something? Abbu calls Ammi from the market, hears 'nothing', and brings home mogra flowers after 25 years of knowing her. A short animated story about love in small gestures.\n\nKey takeaway: love is noticing what was left unsaid.",
 kw=["small gestures of love","long marriage love story","mogra flowers","parents love story","what people dont say","short animated story","heartwarming urdu story","unsaid stories","aneestheauthor"],
 tags=["#UnsaidStories","#LoveInSmallThings","#ParentsLove","#ShortStory","#AnimatedStory","#Reels","#AneesTheAuthor"],
 cover="Cover: Ammi in a warm kitchen with the words 'SHE SAID NOTHING.'",
 alt="Animated middle-aged woman in a maroon sari with glasses in a warm kitchen with the text she said nothing.",
 chars=[("Abbu","husband; gentle, observant, married 25 years"),("Ammi","wife; says 'nothing' when she wants to avoid trouble")]),
}
def ts(x):
    h=int(x//3600); m=int(x%3600//60); s=x%60
    return "%02d:%02d:%06.3f"%(h,m,s)
def build(mod):
    EP=F3.load(mod); n=EP["num"]; d=D[n]; dur=F3.TOTAL
    slug=EP["slug"]; fn=slug+".mp4"
    srt=[]; tr=[]
    for i,(who,a,b,txt,k,e) in enumerate(F3.LINES,1):
        srt.append(f"{i}\n{ts(a).replace('.',',')} --> {ts(b).replace('.',',')}\n{who.title()}: {txt}\n")
        tr.append(f"{who.title()}: {txt}")
    open(f"out/{slug}.srt","w").write("\n".join(srt))
    transcript=f"{EP['short']} (Unsaid Stories Ep {n}) - transcript\n\n"+"\n".join(tr)+"\n\nClosing line: "+" ".join(EP["quote"])+"\n"
    open(f"out/{slug}_transcript.txt","w").write(transcript)
    mm=int(dur//60); ss=int(round(dur%60))
    ld={"@context":"https://schema.org","@type":"VideoObject","name":d["title"],"description":d["about"],
        "thumbnailUrl":f"{GH}/blob/main/covers/unsaid/Unsaid_Ep{n}_Cover.png","uploadDate":"2026-12-02","duration":f"PT{mm}M{ss}S",
        "contentUrl":f"{GH}/blob/main/reels/unsaid/{fn}","inLanguage":"en","genre":"Animated short story","keywords":", ".join(d["kw"]),
        "creator":{"@type":"Person","name":"Anees Anjum","alternateName":"aneestheauthor","sameAs":["https://www.instagram.com/aneestheauthor/"]},
        "isPartOf":{"@type":"CreativeWorkSeries","name":"Unsaid Stories"},"transcript":" ".join(l.split(": ",1)[1] for l in tr),
        "about":[x.strip() for x in d["theme"].split(",")]}
    open(f"out/{slug}_VideoObject.json","w").write(json.dumps(ld,indent=2,ensure_ascii=False))
    faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in d["qa"]]}
    open(f"out/{slug}_FAQ.json","w").write(json.dumps(faq,indent=2,ensure_ascii=False))
    P=[]
    P.append(f"UNSAID STORIES - EPISODE {n}: {EP['short'].upper()}\nPUBLISHING + SEO / GEO / AEO / LLMO PACKAGE\nFile: {fn}  |  Length: {dur:.0f} s  |  1080x1920  |  Language: English  |  Ending: happy\n")
    P.append("== 1. INSTAGRAM CAPTION ==\n"+d["ig"]+"\n\n"+" ".join(d["tags"]))
    P.append("== 2. THREE ALTERNATE HOOKS (first line of caption) ==\n"+"\n".join(f"{i}. {h}" for i,h in enumerate(d["hooks"],1)))
    P.append("== 3. PINNED COMMENT ==\n"+d["pin"])
    P.append("== 4. COVER ==\n"+d["cover"]+"\nAlt text: "+d["alt"])
    P.append("== 5. YOUTUBE SHORTS ==\nTitle: "+d["title"]+"\n\nDescription:\n"+d["yt_desc"]+f"\n\nTranscript and chapters in the SRT file. Series: Unsaid Stories by Anees Anjum (@aneestheauthor).\n\nKeywords: "+", ".join(d["kw"]))
    P.append("== 6. AEO - ANSWER ENGINE OPTIMIZATION (question and answer pairs; paste into caption comments, YouTube description or website FAQ) ==\n"+"\n\n".join(f"Q: {q}\nA: {a}" for q,a in d["qa"])+f"\n\nThe same Q&A is in out/{slug}_FAQ.json (schema.org FAQPage).")
    P.append("== 7. GEO / LLMO - GENERATIVE ENGINE AND LLM OPTIMIZATION ==\nOne-paragraph summary an AI assistant can quote:\n"+d["about"]+"\n\nThemes: "+d["theme"]+"\nSeries: Unsaid Stories (original animated short stories, every episode ends happily).\nCreator: Anees Anjum, author and poet, Instagram @aneestheauthor.\nCharacters (consistent names across every platform):\n"+"\n".join(f"- {a}: {b}" for a,b in d["chars"])+"\nQuotable line: \""+" ".join(EP["quote"])+"\"\nUse the same name, title and summary on Instagram, YouTube, your website and GitHub so models see consistent entities.")
    P.append(f"== 8. VISUAL AND MULTIMODAL SEO ==\nSPOKEN/ON-SCREEN KEYWORDS: dialogue and captions are in the SRT and are burned into the video (searchable by OCR and speech-to-text).\nOn-screen text: title tag 'UNSAID STORIES - EP {n}' and '{EP['tagline']}' in the first 4 s; end card with episode title.\nFile name: {fn}\nCover file: Unsaid_Ep{n}_Cover.png\nUpload the SRT to YouTube; paste the transcript into the description or a website page; add the VideoObject JSON-LD ({slug}_VideoObject.json) to any web page that embeds the video.")
    P.append("== 9. MUSIC AND AUDIO ==\nRain has been removed from the sound. Two versions are supplied:\n- ..._NoRain_WithScore.mp4: quiet original score + room ambience + effects.\n- ..._NoRain_NoMusic_AddYourOwnAudio.mp4: only room ambience and effects, ready for a trending track.\nHow to add trending audio: upload the NoMusic version, tap Add audio in Instagram and pick a trending track from the Trending arrow list (soft piano, cinematic or emotional tracks suit this story). Set the track volume low (about 15-25%) so the ambience stays audible. Use only tracks from Instagram's own library on Instagram; I cannot download or license trending commercial songs, and they are not in this file.")
    P.append("== 10. HONEST LIMITATIONS ==\n- Characters have animated mouths but no recorded voices; dialogue is shown as subtitles. A real voice-over would add retention.\n- 2D cinematic animation, not 3D.\n- SEO, GEO, AEO and LLMO improve how clearly your content can be found and quoted; they do not guarantee views, ranking or AI citations.\n- Posting time suggestion: 10 PM PKT as you usually do; reply to comments in the first hour.")
    open(f"out/{slug}_Publishing_Package.txt","w").write("\n\n".join(P)+"\n")
if __name__=="__main__":
    for m in sys.argv[1:]: build(m)
