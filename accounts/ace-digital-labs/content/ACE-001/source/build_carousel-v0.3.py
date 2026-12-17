"""Build standalone editable HTML slides and a review board; standard library only."""
from pathlib import Path
import json,base64,html
P=Path(__file__).resolve().parent
D=json.loads((P/'carousel-v0.3.json').read_text())
font=''
for stem,family in [('playfair-display','Playfair Display'),('poppins','Poppins')]:
 data=base64.b64encode((P.parent/'assets'/f'{stem}-400.woff2').read_bytes()).decode()
 font+=f'@font-face{{font-family:"{family}";src:url(data:font/woff2;base64,{data}) format("woff2");font-weight:400;font-style:normal;}}'
css=font+'''
*{box-sizing:border-box}html{margin:0;padding:0!important}body{margin:0;padding:0;font-family:var(--font-sans,Arial);color:var(--foreground)}.canvas{width:100%;container-type:inline-size}.slide{width:100%;aspect-ratio:4/5;padding:8%;position:relative;background:#f6f5f1;color:#332423;font-family:Poppins,Arial,sans-serif;overflow:hidden}.dark{background:#680033;color:#f6f5f1}.eyebrow{font-size:3cqw;letter-spacing:.16em;text-transform:uppercase;margin:0 0 3cqw}.title{font-family:'Playfair Display',Georgia,serif;font-weight:400;font-size:6.6cqw;line-height:1.13;margin:0 0 3.2cqw}.cover .title{font-size:8.5cqw;line-height:1.1;margin-top:10cqw;max-width:83cqw}.cover .subtitle{font-size:3.5cqw;line-height:1.5;max-width:69cqw;margin-top:7cqw}.step{font-family:'Playfair Display',Georgia,serif;font-size:7cqw;line-height:1;color:#680033;margin-bottom:2cqw}.support{font-size:3.6cqw;line-height:1.5;margin:0 0 4cqw}.pair{padding:3.2cqw 4cqw;border:1px solid #33242335;margin-top:2.8cqw}.pair.clear{background:#fff;border-left:0.7cqw solid #680033;border-top:0;border-right:0;border-bottom:0}.label{font-size:2.8cqw;letter-spacing:.13em;text-transform:uppercase;margin:0 0 1.8cqw}.phrase{font-size:4.2cqw;line-height:1.4;margin:0}.tag{font-size:3cqw;line-height:1.4;margin:3.2cqw 0 0}.footer{position:absolute;left:8%;right:8%;bottom:5%;border-top:1px solid currentColor;padding-top:2.3cqw;display:flex;justify-content:space-between;font-size:3cqw;letter-spacing:.06em}.bio-lines{margin-top:6cqw}.bio-row{display:flex;align-items:flex-start;gap:3.5cqw;padding:3.4cqw 0;border-bottom:1px solid #33242335}.bubble{flex:none;border:1px solid #680033;color:#680033;width:6cqw;height:6cqw;display:grid;place-items:center;border-radius:50%;font-size:2.8cqw}.bio-row p{font-size:4.1cqw;line-height:1.5;margin:0;padding-top:.2cqw}.checklist .title{font-size:7.6cqw;line-height:1.14;margin:7cqw 0 5cqw}.checks{list-style:none;margin:0;padding:0}.checks li{display:flex;gap:3cqw;align-items:flex-start;font-size:4.1cqw;line-height:1.4;padding:3cqw 0;border-bottom:1px solid #f6f5f155}.box{flex:none;width:3cqw;height:3cqw;border:2px solid currentColor;margin-top:.6cqw}.cta{font-size:3.4cqw;line-height:1.45;margin-top:5cqw}.review{padding:8px}.review .intro{font-size:14px;color:var(--muted-foreground);margin:0 0 16px}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}.review .canvas{min-width:0}.review h2{font-size:13px;margin:0 0 8px;font-weight:400}.review .slide{box-shadow:0 2px 12px #0002}.transcript{margin-top:24px;font-size:14px;line-height:1.7}.transcript summary{cursor:pointer;padding:14px 0}.transcript p{white-space:pre-line}@media(max-width:520px){.grid{grid-template-columns:1fr}}
'''
css+='''
.cover .title{font-size:7.6cqw;line-height:1.08;margin-top:4cqw}.cover .subtitle{font-size:3.4cqw;line-height:1.4;margin-top:3.5cqw}.cover-photo{position:absolute;left:0;right:0;top:63cqw;height:41cqw;overflow:hidden}.cover-photo img{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 100%;filter:saturate(.7)}.photo-credit{font-size:2.4cqw;line-height:1.4}.cover>.photo-credit{position:absolute;left:8%;top:105cqw;margin:0;opacity:.85}.bio-layout{display:grid;grid-template-columns:29cqw 1fr;gap:4cqw;margin-top:5cqw;align-items:stretch}.cake-photo{width:100%;height:68cqw;object-fit:cover;object-position:50% 50%;filter:saturate(.8)}.bio-layout .bio-lines{margin:0}.bio-layout .bio-row{gap:2cqw;padding:2.5cqw 0}.bio-layout .bio-row:first-child{padding-top:0}.bio-layout .bio-row p{font-size:3.6cqw;line-height:1.4}.bio-layout .bubble{width:4.5cqw;height:4.5cqw;font-size:2.5cqw}.bio>.photo-credit{margin:2.5cqw 0 0}.bio>.tag{margin-top:2.5cqw}
'''
def e(t):return html.escape(t)
def article(s):
 i=s['number'];kind=s['kind'];dark=kind in ('cover','checklist')
 a=f'<article class="slide {kind} {"dark" if dark else ""}" aria-label="{e(s["alt"])}"><p class="eyebrow">{e(s["eyebrow"])}</p>'
 if kind=='comparison':a+=f'<div class="step">{i-1:02}</div>'
 title=e(s['title'])
 if kind=='checklist':title='Abra seu perfil<br>e confira:'
 a+=f'<h1 class="title">{title}</h1>'
 if kind=='cover':
  a+=f'<p class="subtitle">{e(s["subtitle"])}</p><div class="cover-photo"><img src="{(P.parent/"assets"/s["photo"]).resolve()}" alt="Fotografia ilustrativa de trabalho em uma padaria"></div><p class="photo-credit">Foto: {e(s["photo_credit"])}</p>'
 if kind=='comparison':
  if s["support"]: a+=f'<p class="support">{e(s["support"])}</p>'
  for key,label in [('vague','Fica a dúvida'),('clear','Mais claro')]:
   a+=f'<div class="pair {key}"><p class="label">{label}</p><p class="phrase">“{e(s[key])}”</p></div>'
  a+=f'<p class="tag">{e(s["tag"])}</p>'
 if kind=='bio':
  a+=f'<div class="bio-layout"><img class="cake-photo" src="{(P.parent/"assets"/s["photo"]).resolve()}" alt="Bolo branco com morangos"><div class="bio-lines">'
  for n,t in enumerate(s['lines'],1):a+=f'<div class="bio-row"><span class="bubble">{n}</span><p>{e(t)}</p></div>'
  a+=f'</div></div><p class="tag">{e(s["tag"])}</p><p class="photo-credit">Foto: {e(s["photo_credit"])}</p>'
 if kind=='checklist':
  a+='<ul class="checks">'+''.join(f'<li><span class="box" aria-hidden="true"></span><span>{e(t)}</span></li>' for t in s['items'])+'</ul>'
  a+=f'<p class="cta">{e(s["cta"])}</p>'
 a+=f'<footer class="footer"><span>@acedigitallabs</span><span>{i:02} / 07</span></footer></article>'
 return a
def doc(body,title):return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><style>{css}</style></head><body>{body}</body></html>'
for s in D['slides']:(P/f'slide-{s["number"]:02}.html').write_text(doc('<main class="canvas">'+article(s)+'</main>',f'ACE-001 slide {s["number"]}'))
board='<main class="review"><p class="intro">ACE-001 · proposta v0.3 · texto v0.4 · revisão de composição</p><div class="grid">'
for s in D['slides']:board+=f'<section class="canvas"><h2>Slide {s["number"]:02}</h2>'+article(s)+'</section>'
board+='</div><details class="transcript"><summary>Ler a legenda proposta</summary><p>'+e(D['caption'])+'</p></details></main>'
(P/'visual-direction-v0.3.html').write_text(doc(board,'ACE-001 Revisão v0.3'))
print('Built 7 standalone slides and review board.')
