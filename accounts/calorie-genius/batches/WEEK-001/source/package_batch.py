from pathlib import Path
from PIL import Image
import json,base64,io,zipfile,html
B=Path(__file__).resolve().parents[1]; A=B.parents[1];C=A/'content'
items=[]
order = ['CG-004', 'CG-007', 'CG-006', 'CG-005', 'CG-008', 'CG-009', 'CG-010']
for day, key in enumerate(order, 1):
 p=C/key
 if key=='CG-004':
  version,count,title='0.4',5,'Too tired to cook? Three backup dinners'
 else:
  post=json.loads((p/'source/content.json').read_text())
  version,count,title=post['version'],post['slides'],post['title']
 imgs=[]
 for i in range(1,count+1):
  file=p/'exports'/f'slide-{i:02}.png';im=Image.open(file);assert im.size==(1080,1440) and im.mode=='RGB'
  im.thumbnail((810,1080));buf=io.BytesIO();im.save(buf,format='JPEG',quality=84);imgs.append('data:image/jpeg;base64,'+base64.b64encode(buf.getvalue()).decode())
 caption=(p/'exports/caption.txt').read_text()
 alt=(p/'exports/accessibility.txt').read_text()
 items.append({'id':key,'day':day,'title':title,'version':version,'images':imgs,'caption':caption,'alt':alt,'slides':count})
viewer='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>
body{margin:0;color:var(--foreground);font:14px var(--font-sans,Arial);line-height:1.5}.wrap{max-width:660px;margin:auto}.days{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:12px}button{font:inherit;padding:8px 12px;border:1px solid var(--border);border-radius:var(--radius,7px);color:var(--foreground);background:var(--secondary);cursor:pointer}button.active{background:var(--primary);color:var(--primary-foreground)}.post{display:flex;gap:20px;align-items:flex-start}.art{width:58%;min-width:0}.copy{flex:1;min-width:0}img{width:100%;display:block}nav{display:flex;align-items:center;justify-content:space-between;margin:10px 0;gap:6px}nav button{padding:7px 10px}.muted{color:var(--muted-foreground);font-size:12px}h3{font-size:18px;margin:0 0 8px}p{white-space:pre-line}a{color:var(--primary)}details{font-size:12px;margin-top:12px}@media(max-width:520px){.post{display:block}.art{width:100%;max-width:390px;margin:auto}.copy{margin-top:16px}nav{margin-bottom:14px}}
</style></head><body><div class="wrap"><div class="days" id="days"></div><div class="post"><div class="art"><img id="slide"><nav><button id="prev">← Previous</button><span id="count"></span><button id="next">Next →</button></nav></div><div class="copy"><h3 id="title"></h3><span class="muted" id="status"></span><p id="caption"></p><details><summary>Image notes & sources</summary><p>AI-generated serving illustrations. They do not establish portions or nutrient values. Recipe estimates use the listed ingredients; product comparisons use manufacturer US labels. The final post includes a crop of the published Calorie Genius US App Store screenshot. Detailed references are included with each post.</p><p id="credit"></p></details><details><summary>Accessible slide text</summary><p id="alt"></p></details><p class="muted">Proposed daily sequence · Dates unset<br>Drafts for review · Not scheduled</p></div></div></div><script>
const posts=DATA;let p=0,s=0;const el=id=>document.getElementById(id);posts.forEach((v,i)=>{const b=document.createElement('button');b.textContent='Day '+v.day;b.onclick=()=>{p=i;s=0;draw()};el('days').appendChild(b)});function draw(){const v=posts[p];el('slide').src=v.images[s];el('slide').alt=v.title+', slide '+(s+1);el('count').textContent=(s+1)+' / '+v.slides;el('title').textContent=v.title;el('status').textContent=v.id+' · Draft v'+v.version;el('caption').textContent=v.caption;el('alt').textContent=v.alt;el('credit').innerHTML=v.id==='CG-004'?'Cover photo by <a href="https://unsplash.com/@thephotographermom?utm_source=ace_digital_labs_content&utm_medium=referral">Shashi Chaturvedula</a> on <a href="https://unsplash.com/photos/cooked-rice-with-green-peas-and-carrots-on-stainless-steel-bowl-oYvZ-stypr4?utm_source=ace_digital_labs_content&utm_medium=referral">Unsplash</a>. CG-004 meal illustrations are generated.':'';[...el('days').children].forEach((b,i)=>{b.classList.toggle('active',i===p);b.setAttribute('aria-pressed',String(i===p))})}el('prev').onclick=()=>{s=(s-1+posts[p].slides)%posts[p].slides;draw()};el('next').onclick=()=>{s=(s+1)%posts[p].slides;draw()};draw();
</script></body></html>'''
(B/'review.html').write_text(viewer.replace('DATA',json.dumps(items)))
for i in items[1:]: (C/i['id']/'review.html').write_text(viewer.replace('DATA',json.dumps([i])))
meta=[{k:v for k,v in i.items() if k not in ['images','alt']} for i in items];(B/'manifest.json').write_text(json.dumps(meta,indent=2))
text='# WEEK-001 — Calorie Genius\n\nDraft batch v0.2 · 2026-12-06 · Seven posts / 20 slides. Daily growth direction and batch production accepted; individual drafts for review. No publication dates or times assigned.\n\n[Interactive review](review.html) · [Download package](Calorie-Genius-WEEK-001-v0.2.zip)\n\n| Day | Item | Topic | Slides |\n| --- | --- | --- | ---: |\n'
for i in items:text+=f"| {i['day']} | [{i['id']} v{i['version']}](../../content/{i['id']}/brief.md) | {i['title']} | {i['slides']} |\n"
text+='''
## Review and handoff

Review the seven drafts and captions in the viewer. CG-004 v0.4 is unchanged; the other six posts are revised v0.2 drafts. Rice moves to Day 2 and yogurt to Day 4. No claim that these topics have proven viral performance.

Each content folder includes final PNG exports, caption, slide copy/accessibility text, editable source, research and asset provenance. Images generated with the built-in image tool are serving illustrations; CG-004 also retains its credited Unsplash cover. Generation prompts are in source/image-prompts.json and source/image-prompts-v0.2.json. The Day 7 review screen is cropped from the published US App Store image. Its provenance is in CG-010/source/app-store.json. No paid AI APIs used.

Meal estimates use explicit ingredient weights and USDA SR Legacy data, with a Chobani reference label for overnight oats. Product comparisons use Stonyfield and StarKist US labels checked 2026-12-06. These recipes are not kitchen-tested. Approximation symbols are omitted where estimates are already labeled.

## Regeneration

Run source/calculate_nutrition.py with Python 3, then source/build_batch.py and source/package_batch.py in a Pillow environment. The current Mac environment is /Users/joaopauloaquino/Developer/AceDigitalLabs/calorie-genius-content/.venv/bin/python. Renderer references macOS Georgia/Arial; fonts and environments are not bundled. CG-004 retains its own source/render.py. Keep relative account directory structure when unpacking.

## Release and learning

Next: creative review, then a publishing instruction specifying start date and time zone. Before release, check native TikTok crops and AI labeling and verify destination TikTok @caloriegeniusapp under shared Metricool brand 8605074. No automatic Ace Instagram cross-post. No publication or replies performed.

Record available views, saves, shares, comments and follower/profile signals at 24h, 72h and seven days. The account-level follower change cannot be attributed to an individual post without evidence. Use the first 14 days to decide what to repeat; consider the additional-post experiment only after comparing quality and workload.
'''
(B/'README.md').write_text(text)
# Deliver current items only, excluding historical rejected exports and duplicated embedded viewers.
zip_path=B/'Calorie-Genius-WEEK-001-v0.2.zip'
with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED) as z:
 for i in items:
  p=C/i['id']
  for f in p.rglob('*'):
   if not f.is_file() or f.suffix=='.zip' or f.name=='review.html' or 'archive' in f.parts or '__pycache__' in f.parts or f.name.startswith('.'):continue
   if i['id']=='CG-010' and f.name=='meal.png':continue
   if i['id']=='CG-004':
    if f.name.startswith('render-v') or 'v0.1' in f.name:continue
    if f.parts[len(p.parts)]=='assets' and f.suffix in ['.png','.jpg','.jpeg'] and f.name not in ['food-bowl.jpg','chicken-rice-v0.2.png','tuna-sandwich-v0.2.png','white-beans-v0.2.png']:continue
   z.write(f,f.relative_to(A))
 for f in B.rglob('*'):
  if not f.is_file() or f.suffix=='.zip' or '__pycache__' in f.parts or f.name.startswith('.') or f.name in ['food.csv','food_nutrient.csv','food_portion.csv','document_batch.py','layout-boxes.json'] or f.parent.name=='assets':continue
  z.write(f,f.relative_to(A))
print(f'20 PNG slides. ZIP: {zip_path.stat().st_size/1024/1024:.1f} MiB. Viewer: {(B/"review.html").stat().st_size/1024/1024:.1f} MiB.')
