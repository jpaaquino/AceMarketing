from art import *
from pathlib import Path
from PIL import ImageFont
from functools import lru_cache
import html,zipfile,io
here=Path(__file__).resolve().parent
week=here.parent
account=week.parents[1]
root=account.parents[1]
def write(path,s):path.parent.mkdir(exist_ok=True,parents=True);path.write_text(s+'\n')
@lru_cache(None)
def font(n,i):return ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',n,index=i)
def label(x,y,t,n,i=0,c=ink,anchor='lm'):
 d.text((x,y),t,c,font(n,i),anchor=anchor)
def flow(y,t,size,height,i=8,c=ink,x=90,width=850):
 for n in range(size,35,-1):
  f=font(n,i);ls=['']
  for word in t.split():
   test=(ls[-1]+' '+word).strip()
   if f.getlength(test)>width:ls.append(word)
   else:ls[-1]=test
  step=round(n*1.21)
  if len(ls)*step<=height and max(f.getlength(l) for l in ls)<=width:break
 else:raise ValueError(t)
 for j,l in enumerate(ls):label(x,y+step*(j-(len(ls)-1)/2),l,n,i,c)
def badge(x,y,w,h,fill,r=36,stroke=0):
 d.rounded_rectangle((x,y,x+w,y+h),r,fill,ink,stroke)
def place(x,y,w):
 a=art.resize((w,round(w*art.height/art.width)),Image.Resampling.LANCZOS);im.paste(a,(x-w//2,y-a.height//2),a)
def spark(x,y,r):
 d.polygon([(x,y-r),(x+r*.25,y-r*.22),(x+r*.81,y),(x+r*.25,y+r*.22),(x,y+r),(x-r*.25,y+r*.22),(x-r*.81,y),(x-r*.25,y-r*.22)],ink)
def header(k):
 for j in range(3):badge(90+j*286,156,268,12,ink if j<k else '#ffffff',6)
 label(90,237,'Vamos Espanha!',45,8);label(929,237,'0%d  /  03'%k,33,0,ink,'rm')
def footer(t):
 d.line((90,1355,930,1355),ink,4)
 flow(1440,t,44,124,0)
def save(k,desc):
 fn='slide-%02d.png'%k;out=p/'exports'/fn;out.parent.mkdir(exist_ok=True,parents=True);im.save(out)
 z.write(out,folder+fn)
 a=im.resize((135,240),Image.Resampling.LANCZOS);sheet.paste(a,(((idx-1)%2*3+k-1)*135,(idx-1)//2*240))
 alt.append(desc)
 return f'<img loading="lazy" src="../../content/{id}/exports/{fn}" alt="{html.escape(desc)}">'
review='''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Vamos Espanha! • 14–20 dez</title><style>body{background:#fffaed;color:#172339;font:18px system-ui;margin:4vw auto;max-width:1080px;padding:0 16px}article{margin:54px 0;border-top:2px solid;padding-top:12px}section{display:flex;gap:1%;overflow:auto;scroll-snap-type:x mandatory}img{width:32.6%;flex:none;scroll-snap-align:start;border-radius:12px}button,a{font:inherit;background:#172339;color:white;display:inline-block;padding:8px 14px;border:none;border-radius:22px;text-decoration:none;cursor:pointer;margin:3px}p{max-width:740px;line-height:1.55}@media(max-width:650px){img{width:85%}}</style><h1>Vamos Espanha!</h1><p>14 a 20 de dezembro de 2026 · @vamosespanha<br>Rascunhos para revisão · Horários sugeridos de Brasília</p>'''+''.join(f'<a href="#VE-{2*j+1:03}">{14+j} dez</a>' for j in range(7))
sheet=Image.new('RGB',(810,1680))
rows=[];ideas=[];schedule=[]
z=zipfile.ZipFile(week/'Vamos-Espanha-14-20-dez.zip','w',zipfile.ZIP_DEFLATED)
for idx,s in enumerate((here/'posts.txt').read_text().splitlines(),1):
 name,title,hook,q,a,b,key,why,es,pt,tip,cta,cap,ref,illustration,rationale=s.split('|')
 id=f'VE-{idx:03}';day=14+(idx-1)//2;hour=12 if idx%2 else 19
 slot=f'2026-12-{day} {hour}:00';folder=f'{day}-dez_{hour}h_{id}/'
 p=account/'content'/id;alt=[];art=sticker(name);answer=a if key=='A' else b
 theme=['#ffcc43','#a5d6ff','#8ce3c8','#ffac96','#d0baff','#ffd972','#ffb9cf'][(idx-1)%7]
 im=Image.new('RGB',(1080,1920),theme);d=ImageDraw.Draw(im);header(1)
 place(508,486,420);spark(240,430,45);spark(773,509,33);spark(746,403,17)
 flow(824,hook,92,326);flow(1051,q,47,122,2)
 for j,t in enumerate([a,b]):
  y=1140+j*145;badge(95,y+7,840,120,ink,31);badge(88,y,840,120,paper,31,5)
  badge(112,y+21,78,78,ink,39);label(151,y+60,'AB'[j],41,8,paper,'mm');flow(y+60,t,49,102,0,ink,218,680)
 label(90,1491,'Escolheu? Deslize pra conferir.',38,0)
 pics=save(1,f'Ilustração de {illustration}. {hook} {q} A. {a} B. {b}')
 im=Image.new('RGB',(1080,1920),paper);d=ImageDraw.Draw(im);header(2)
 badge(90,372,265,87,theme,42);label(222,415,'LETRA '+key,37,8,ink,'mm');place(790,449,312)
 flow(750,answer,102,348);flow(1119,why,61,407,2);footer('Agora, uma frase pra usar.')
 pics+=save(2,f'Letra {key}. {answer} {why}')
 im=Image.new('RGB',(1080,1920),theme);d=ImageDraw.Draw(im);header(3)
 label(90,389,'EM ESPANHOL',38,8)
 flow(624,es,88,410)
 badge(90,875,840,8,ink,4)
 flow(1009,pt,62,222,0);flow(1227,tip,46,184,2);footer(cta)
 pics+=save(3,f'{es} {pt} {tip} {cta}')
 caption=title+'\n\n'+cap
 write(p/'caption.md',caption);write(p/'accessibility.md','\n\n'.join(f'{k+1}. {t}' for k,t in enumerate(alt)))
 z.writestr(folder+'legenda.txt',caption);z.write(p/'accessibility.md',folder+'acessibilidade.txt')
 review+=f'''<article id="{id}"><small>{day} dez · {hour}h · {id}</small><h2>{title}</h2><section>{pics}</section><p>{cap}</p><button onclick="navigator.clipboard.writeText(this.previousElementSibling.innerText).then(()=>this.textContent='Legenda copiada').catch(()=>this.textContent='Selecione o texto acima')">Copiar legenda</button></article>'''
 link='../../batches/'+week.name
 write(p/'research.md',f'# {id} · 2026-12-13\n\n{rationale}\n\n[Evidence, limitations and dates]({link}/research.md) · Lesson source {ref}.')
 write(p/'assets/REGISTER.md',f'# {id} · 2026-12-13\n\nOriginal illustration of “{illustration}” on slides 1–2 and original layouts throughout. Created for Vamos Espanha! with [drawing source](../{link}/source/art.py) and [renderer](../{link}/source/render.py). Local Avenir Next rendered as pixels. No font files distributed. No stock, external provider IDs, third-party imagery, audio, downloads or credit lines.')
 write(p/'brief.md',f'''# {id} · {title}

Vamos Espanha! · TikTok photo carousel · v1 draft selected by assistant for review · proposed {slot} America/Sao_Paulo. Approval, reviewer, actual date and URL unset. Phone publishing by owner only.

Help Brazilian beginners traveling or living in Spain practice everyday Spanish. Brazilian Portuguese instruction, Spain Spanish example. {rationale} Compare shares, saves and relevant replies per view after 24 hours and 7 days where available.

1. Object illustration and choice — {hook} {q} A. {a} B. {b}
2. Answer — {key}. {answer} {why}
3. Practice — {es} {pt} {tip} {cta}

[Evidence](research.md) · [Artwork](assets/REGISTER.md) · [Copy source, row {idx}]({link}/source/posts.txt) · [Renderer]({link}/source/render.py) · [Caption](caption.md) · [Alt text](accessibility.md) · [Exports](exports/)

Check the three numbered 1080 × 1920 PNGs in order in the native phone preview, including interface overlap, crop and sound. Visual identity and slots proposed. No release authorization.''')
 rows.append(f'| {id} | Vamos Espanha! | TikTok photos | {title} | Draft v1 | Unassigned | Proposed {slot} São Paulo | Review on phone | [Brief](../accounts/vamos-espanha/content/{id}/brief.md) |')
 ideas.append(f'- VE-I{idx:03} · [{hook}](content/{id}/research.md) · Drafted as {id}. {rationale}')
 schedule.append(f'- {slot} · [{id} · {title}](review.html#{id})')
write(week/'review.html',review+'</html>')
write(account/'IDEAS.md','# Vamos Espanha! · 2026-12-13\n\n'+'\n'.join(ideas)+f'\n- VE-I015 · [Por que 12 uvas?](batches/{week.name}/research.md) · Backlog. Teach campanadas through the midnight ritual before December 31. A timely culture quiz to share with friends.')
write(week/'README.md','''# Vamos Espanha! · December 14–20, 2026

[Review all drafts](review.html) · [Research](research.md) · [Phone package](Vamos-Espanha-14-20-dez.zip)

Proposed São Paulo times. Owner reviews and posts from @vamosespanha on phone. Each folder contains three PNGs in swipe order, a title and caption separated by a blank line, and accessibility text. No soundtrack. Check any automatically selected sound before posting. No scheduling or approval recorded.

Edit source/posts.txt and run /usr/bin/python3 source/render.py on Mac with Pillow and Avenir Next. Regenerates this batch and item drafts. Preserve later revisions before rerunning.

'''+'\n'.join(schedule))
z.writestr('LEIA-ME.txt','@vamosespanha • Rascunhos. Horários sugeridos de Brasília. Cada pasta contém um post. Use as fotos 01, 02 e 03 nessa ordem. A primeira linha de legenda.txt é o título. Confira o corte e o áudio no TikTok antes de publicar.')
z.close();sheet.save(week/'overview.png')
board=root/'docs/WORKBOARD.md';txt=board.read_text()
if '| VE-001 |' not in txt:board.write_text(txt.replace('First Vamos content is open.',f'[Review 14 drafts](../accounts/vamos-espanha/batches/{week.name}/review.html).').replace('\n\nStatuses: Research','\n'+'\n'.join(rows)+'\n\nStatuses: Research'))
