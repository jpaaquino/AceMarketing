"""Build ACE-001 editable editorial slides, board and copy exports. Stdlib only."""
from pathlib import Path
import json,base64,html
P=Path(__file__).resolve().parent
D=json.loads((P/'carousel-v0.9.json').read_text())
font=''
for stem,family in [('playfair-display','Playfair Display'),('poppins','Poppins')]:
 data=base64.b64encode((P.parent/'assets'/f'{stem}-400.woff2').read_bytes()).decode()
 font+=f'@font-face{{font-family:"{family}";src:url(data:font/woff2;base64,{data}) format("woff2");font-weight:400;}}'
css=font+'''
*{box-sizing:border-box}html,body{margin:0;padding:0!important}body{font-family:Poppins,Arial,sans-serif}
.canvas{width:100%;container-type:inline-size}.slide{--paper:#f6f5f1;--ink:#332423;--accent:#680033;position:relative;width:100%;aspect-ratio:4/5;background:var(--paper);color:var(--ink);overflow:hidden}
.dark{--paper:#680033;--ink:#f6f5f1;--accent:#f6f5f1}.espresso{--paper:#332423;--ink:#f6f5f1;--accent:#f6f5f1}
.masthead{position:absolute;top:6cqw;left:7cqw;right:7cqw;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid currentColor;padding-bottom:2.6cqw;font-size:2.1cqw;letter-spacing:.15em;text-transform:uppercase}
.brand{letter-spacing:.22em}.series{font-size:1.9cqw;letter-spacing:.08em}
.footer{position:absolute;left:7cqw;right:7cqw;bottom:4.4cqw;display:flex;justify-content:space-between;align-items:center;font-size:2.35cqw;letter-spacing:.03em}
.folio{display:flex;align-items:center;gap:2cqw}.folio:before{content:'';width:10cqw;height:1px;background:currentColor;opacity:.5}
h1,h2,p{margin:0}h1,h2{font-family:'Playfair Display',Georgia,serif;font-weight:400}
.eyebrow{font-size:2.5cqw;letter-spacing:.14em;text-transform:uppercase}
.cover h1{position:absolute;top:19cqw;left:7cqw;font-size:11cqw;line-height:1.03;letter-spacing:-.035em;color:#680033}
.cover .subtitle{position:absolute;top:46cqw;left:7cqw;width:70cqw;font-size:3.15cqw;line-height:1.5}
.cover-photo{position:absolute;top:59cqw;left:0;width:100%;height:51cqw;object-fit:cover;object-position:50% 100%;filter:grayscale(1)}
.cover-question{position:absolute;top:69cqw;left:7cqw;width:53cqw;height:41cqw;padding:4.5cqw;background:#680033;color:#f6f5f1}
.cover-question h2{font-size:7.1cqw;line-height:1.1;letter-spacing:-.025em}.cover-question .arrow{font-family:Arial,sans-serif;font-size:3.8cqw;line-height:1;margin-top:2cqw;display:block}
.credit{position:absolute;top:112cqw;left:7cqw;font-size:2.1cqw;line-height:1.4}
.comparison .eyebrow{position:absolute;left:7cqw;top:21cqw;color:var(--accent)}
.step{position:absolute;right:7cqw;top:15cqw;font:400 19cqw/.95 'Playfair Display',Georgia,serif;color:var(--accent);opacity:.18;letter-spacing:-.055em}
.comparison h1{position:absolute;left:7cqw;top:32cqw;width:81cqw;font-size:7.7cqw;line-height:1.08;letter-spacing:-.025em}
.comparison .examples{position:absolute;left:7cqw;right:7cqw;top:55cqw}
.label{font-size:2.35cqw;letter-spacing:.12em;text-transform:uppercase;margin-bottom:2cqw}
.vague .phrase{font-size:3.6cqw;line-height:1.45;max-width:79cqw}
.vague{opacity:.8;padding-bottom:4cqw;border-bottom:1px solid color-mix(in srgb,var(--ink) 30%,transparent)}
.clear{padding-top:4cqw}.clear .label{color:var(--accent);display:flex;gap:2cqw;align-items:center}.clear .label:before{content:'↳';font:3.4cqw/1 Arial;letter-spacing:0}
.clear .phrase{font-family:'Playfair Display',Georgia,serif;font-size:6cqw;line-height:1.18;letter-spacing:-.015em;color:var(--accent);max-width:83cqw}
.tag{position:absolute;bottom:13.5cqw;left:7cqw;right:7cqw;font-size:2.4cqw;line-height:1.4}
.bio h1{position:absolute;top:23cqw;left:7cqw;width:53cqw;font-size:7.5cqw;line-height:1.08;letter-spacing:-.025em;color:#680033;z-index:1}
.cake-photo{position:absolute;top:16cqw;right:0;width:36cqw;height:48cqw;object-fit:cover;object-position:center;filter:saturate(.55)}
.bio-lines{position:absolute;top:57cqw;left:7cqw;right:7cqw;background:#f6f5f1;border-top:1px solid #680033;padding-top:1.5cqw}
.bio-row{display:grid;grid-template-columns:5cqw 1fr;gap:3cqw;padding:2.3cqw 0;border-bottom:1px solid #33242330;align-items:start}
.bio-row span{font-size:2.2cqw;color:#680033;padding-top:.7cqw}.bio-row p{font-size:3.6cqw;line-height:1.4;max-width:74cqw}
.bio .tag{bottom:16cqw}.bio .credit{top:112cqw}
.checklist .eyebrow{position:absolute;top:21cqw;left:7cqw}
.checklist h1{position:absolute;top:31cqw;left:7cqw;width:85cqw;font-size:8.1cqw;line-height:1.08;letter-spacing:-.025em}
.checks{position:absolute;top:56cqw;left:7cqw;right:7cqw;list-style:none;margin:0;padding:0}
.checks li{display:grid;grid-template-columns:4cqw 1fr;gap:3cqw;font-size:3.5cqw;line-height:1.4;padding:2.5cqw 0;border-bottom:1px solid #f6f5f140}
.box{width:2.7cqw;height:2.7cqw;border:1px solid currentColor;margin-top:.65cqw}
.cta{position:absolute;left:7cqw;right:7cqw;bottom:12cqw;font-size:3cqw;line-height:1.45;letter-spacing:.015em}
.review{padding:20px;background:#e8e3de}.intro{color:#332423;font:14px Arial;margin:0 0 20px}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}.grid .canvas{min-width:0}.transcript{color:#332423;font:16px/1.6 Arial;white-space:pre-line;margin-top:20px}@media(max-width:520px){.grid{grid-template-columns:1fr}}
'''
def e(t):return html.escape(t)
def article(s):
 i=s['number'];kind=s['kind'];theme='dark' if i in (3,7) else 'espresso' if i==5 else ''
 a=f'<article class="slide {kind} {theme}" aria-label="{e(s["alt"])}">'
 a+='<header class="masthead"><span class="brand">ACE DIGITAL LABS</span><span class="series">Clareza no perfil</span></header>'
 if kind=='cover':
  a+='<h1>Seu negócio<br>tem valor.</h1>'
  a+=f'<p class="subtitle">{e(s["subtitle"])}</p><img class="cover-photo" src="{P.parent/"assets"/s["photo"]}" alt="Bancada de padaria com massas e utensílios">'
  a+='<div class="cover-question"><h2>Seu perfil<br>deixa isso<br>claro?</h2><span class="arrow" aria-hidden="true">→</span></div>'
  if s.get("show_photo_credit",True): a+=f'<p class="credit">Foto: {e(s["photo_credit"])}</p>'
 elif kind=='comparison':
  a+=f'<p class="eyebrow">{i-1:02} / {e(s["eyebrow"])}</p><span class="step" aria-hidden="true">{i-1:02}</span><h1>{e(s["title"])}</h1><div class="examples">'
  for key,label in [('vague','Fica a dúvida'),('clear','Mais claro')]:
   a+=f'<div class="{key}"><p class="label">{label}</p><p class="phrase">“{e(s[key])}”</p></div>'
  a+=f'</div><p class="tag">{e(s["tag"])}</p>'
 elif kind=='bio':
  a+='<h1>As quatro<br>respostas.<br>Uma bio.</h1>'
  a+=f'<img class="cake-photo" src="{P.parent/"assets"/s["photo"]}" alt="Bolo branco com morangos"><div class="bio-lines">'
  for n,line in enumerate(s['lines'],1):a+=f'<div class="bio-row"><span>{n:02}</span><p>{e(line)}</p></div>'
  a+=f'</div><p class="tag">{e(s["tag"])}</p>'
  if s.get("show_photo_credit",True): a+=f'<p class="credit">Foto: {e(s["photo_credit"])}</p>'
 elif kind=='checklist':
  a+=f'<p class="eyebrow">{e(s["eyebrow"])}</p><h1>Clareza também<br>é posicionamento.</h1>'
  a+='<ul class="checks">'+''.join(f'<li><span class="box" aria-hidden="true"></span><span>{e(t)}</span></li>' for t in s['items'])+'</ul>'
  a+=f'<p class="cta">{e(s["cta"])}</p>'
 a+=f'<footer class="footer"><span>@acedigitallabs</span><span class="folio">{i:02} / 07</span></footer></article>'
 return a

def doc(body,title):return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><style>{css}</style></head><body>{body}</body></html>'
for s in D['slides']:(P/f'slide-{s["number"]:02}.html').write_text(doc('<main class="canvas">'+article(s)+'</main>',f'ACE-001 slide {s["number"]}'))
board='<main class="review"><p class="intro">ACE-001 · artwork v0.6 · copy v0.7 · caption v0.8 · caption approved 2026-12-05</p><div class="grid">'
board+=''.join('<section class="canvas">'+article(s)+'</section>' for s in D['slides'])
board+='</div><details class="transcript"><summary>Legenda aprovada</summary>'+e(D['caption'])+'</details></main>'
(P/'visual-direction-v0.9.html').write_text(doc(board,'ACE-001 Delivery v0.9'))
(P.parent/'exports'/'caption.txt').write_text(D['caption']+'\n')
(P.parent/'exports'/'accessibility.txt').write_text('\n\n'.join(f'Slide {s["number"]:02}\n{s["alt"]}' for s in D['slides'])+'\n')
print('Built seven standalone slides, review board, caption and accessibility copy.')
