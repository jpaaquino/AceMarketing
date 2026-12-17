from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import random, math, json, base64, html
P=Path(__file__).resolve().parent.parent
O=P/'exports'; O.mkdir(exist_ok=True)
TOTALS=json.loads((P/'source/nutrition/totals.json').read_text())
W,H=1080,1440
cream='#F5F0E5'; green='#193E32'; orange='#BD4A2E'; pale='#E1E5CF'; ink='#20392F'
F=Path('/System/Library/Fonts/Supplemental')
def font(n,serif=False,italic=False):return ImageFont.truetype(str(F/('Georgia Italic.ttf' if italic else 'Georgia.ttf' if serif else 'Arial.ttf')),n)
def text(x,y,s,n=36,color=ink,serif=False,italic=False):
 for i,line in enumerate(s.split('\n')):d.text((x,y+i*int(n*1.17)),line,font=font(n,serif,italic),fill=color)
def wrap(s,n,width):
 lines=[];line=''
 for word in s.split():
  nxt=(line+' '+word).strip()
  if d.textlength(nxt,font=font(n))>width:lines.append(line);line=word
  else:line=nxt
 return '\n'.join(lines+[line])
def base(num,bg=cream,fg=green):
 global im,d
 im=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(im)
 text(74,76,'CALORIE GENIUS',25,fg);text(711,78,'EVERYDAY FOOD',20,fg)
 d.line((74,124,972,124),fill=fg,width=1)
 text(74,1330,'@caloriegeniusapp',22,fg);text(885,1330,f'{num:02} / 05',22,fg)
def save(n):im.save(O/f'slide-{n:02}.png')
def photo(name):
 global d
 im.paste(ImageOps.fit(Image.open(P/'assets'/name).convert('RGB'),(898,420),centering=(.5,.5)),(74,416));d=ImageDraw.Draw(im)
def protein(s):
 d.rectangle((74,774,972,836),fill=cream);text(96,791,s,23,green)
def recipe(n,title,eyebrow,name,prot,ingredients,method,bg=cream,fg=green):
 base(n,bg,fg)
 text(74,169,eyebrow+'  /  EXAMPLE FOR 1',22,fg)
 text(74,215,title,76,fg,True)
 photo(name);protein(prot)
 text(74,865,ingredients,31,fg)
 d.line((74,997,972,997),fill=fg,width=1)
 text(74,1020,wrap(method,30,885),30,fg)
 totals=TOTALS[str(n)]['display']
 text(74,1162,'ESTIMATED PER SERVING',18,fg)
 d.rectangle((74,1192,972,1282),fill=cream)
 values=[('≈'+str(totals['kcal']),'CALORIES'),(str(totals['protein_g'])+'g','PROTEIN'),(str(totals['carbs_g'])+'g','CARBS'),(str(totals['fat_g'])+'g','FAT')]
 for j,(value,label) in enumerate(values):
  x=95+j*224;text(x,1196,value,42,green);text(x,1248,label,20,green)
 text(74,1294,'Based on listed portions. Brands and amounts vary.',18,fg)
 save(n)
base(1)
text(74,178,'Too tired\nto cook?',119,green,True)
text(79,480,'Keep these 3 dinners on standby.',35,green)
cover=Image.open(P/'assets/food-bowl.jpg')
im.paste(ImageOps.fit(cover,(1080,645),centering=(.5,.52)),(0,594));d=ImageDraw.Draw(im)
d.rectangle((74,1008,598,1269),fill=green)
text(107,1045,'A little less\n“what’s for dinner?”',47,cream,True)
text(109,1186,'3 IDEAS  +  A SHOPPING LIST  →',23,cream)
save(1)
recipe(2,'Chicken\nburrito bowl.','01  /  HEAT & ASSEMBLE','chicken-rice-v0.2.png',
 'PROTEIN SOURCE: 4 OZ SKINLESS CHICKEN BREAST + BEANS',
 '1 cup cooked rice · ⅓ cup drained black beans (60g)\n⅓ cup frozen corn · 2 tbsp salsa\nUse skinless rotisserie breast for the shortcut.',
 'Heat rice and corn as directed. Warm the drained beans and chicken, then assemble and add salsa. If reheating leftovers, heat to 165°F throughout.')
recipe(3,'The tuna\nsalad sandwich.','02  /  NO STOVE','tuna-sandwich-v0.2.png',
 'PROTEIN SOURCE: 5 OZ CAN TUNA IN WATER, DRAINED',
 '2 whole-wheat slices (32g each) · 1 tbsp mayonnaise\nLettuce + sliced tomato\nMix the tuna with mayo; season to taste.',
 'Pile onto bread with lettuce and tomato. Add a squeeze of lemon if you have it. Dinner can be a sandwich.',orange,cream)
recipe(4,'Tomato &\nwhite bean stew.','03  /  ONE POT','white-beans-v0.2.png',
 'PROTEIN SOURCE: 1 CUP (180g) DRAINED CANNELLINI',
 '½ cup canned diced tomatoes · ½ cup frozen spinach\n¼ cup water · garlic powder to taste\n1 whole-wheat slice (32g), toasted, on the side',
 'Simmer everything except the toast, following the spinach pack’s cooking directions. Mash a few beans to thicken; season and serve.',green,cream)
base(5)
text(74,175,'FOR YOUR NEXT GROCERY RUN',23,orange)
text(74,234,'Your backup\ndinner shelf.',86,green,True)
text(74,475,'Pick one dinner. Start with what you have.',32,green)
left=['Cooked chicken','Canned tuna','Canned black beans','Canned cannellini beans','Rice pouches','Wholegrain bread']
right=['Frozen corn + spinach','Lettuce + tomato','Canned diced tomatoes','Salsa + mayonnaise']
text(74,583,'PROTEIN + BASE',23,orange)
for i,t in enumerate(left):
 y=638+i*62;d.rectangle((75,y+9,94,y+28),outline=green,width=2);text(113,y,t,28)
text(590,583,'VEG + EXTRAS',23,orange)
for i,t in enumerate(right):
 y=638+i*76;d.rectangle((590,y+9,609,y+28),outline=green,width=2);text(628,y,t,26)
text(74,1061,'Plus pantry seasoning. Adjust amounts to your appetite.',27,green)
d.rectangle((74,1158,972,1277),fill=green)
text(106,1192,'Save this for a low-energy evening.',34,cream,True)
save(5)
thumbs=[]
for n in range(1,6):
 a=Image.open(O/f'slide-{n:02}.png');assert a.size==(1080,1440);a.thumbnail((324,432));thumbs.append(a)
sheet=Image.new('RGB',(1012,904),'#DDD8CD')
for i,a in enumerate(thumbs):sheet.paste(a,(10+(i%3)*334,10+(i//3)*452))
sheet.save(O/'contact-sheet.png')
caption='For the evenings when cooking feels like one task too many. Three backup dinners with a clear protein source in each. Which one would you keep on standby?\n\nEstimated nutrition is for the listed portions; brands and amounts vary. Based on USDA data and a reference tuna label. Meal images are AI-generated serving suggestions; cover photo: Shashi Chaturvedula / Unsplash.'
(P/'caption.md').write_text('# CG-004 caption — draft v0.3\n\n'+caption+'\n')
(O/'caption.txt').write_text(caption+'\n')
alts=['Cream and forest-green cover: Too tired to cook? Keep these 3 dinners on standby. Unsplash food photograph.', 'Chicken burrito bowl with a realistic AI-generated serving image. Example for one: 4 oz cooked chicken, one cup cooked rice, one-third cup each black beans and corn, two tablespoons salsa. Preparation steps included.', 'Tuna salad sandwich with a realistic AI-generated serving image. Example for one: one 5 oz can tuna, drained, one tablespoon mayonnaise, two wholegrain bread slices, lettuce and tomato. Preparation steps included.', 'Tomato and white bean stew with a realistic AI-generated serving image. Example for one: one cup drained cannellini beans, half a cup each canned diced tomatoes and frozen spinach, quarter cup water, garlic powder and one slice toast. Preparation steps included.', 'Shopping checklist: cooked chicken, canned tuna, black beans, cannellini beans, rice pouches, wholegrain bread, frozen corn and spinach, lettuce, tomato, canned tomatoes, salsa and mayonnaise. Adjust amounts to appetite; save for a low-energy evening.']
for slide in [2,3,4]:
 t=TOTALS[str(slide)]['display'];alts[slide-1]+=f" Estimated per serving: approximately {t['kcal']} calories, {t['protein_g']}g protein, {t['carbs_g']}g carbs and {t['fat_g']}g fat. Brands and amounts vary."
(O/'accessibility.txt').write_text('\n\n'.join(f'{i+1}. {a}' for i,a in enumerate(alts)))
# Self-contained review viewer; attribution links are present alongside the photo preview.
slides=[base64.b64encode((O/f'slide-{i:02}.png').read_bytes()).decode() for i in range(1,6)]
viewer='''<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;color:var(--foreground);font:14px var(--font-sans,Arial)}.wrap{max-width:460px;margin:auto}img{width:100%;display:block}nav{display:flex;justify-content:space-between;align-items:center;margin:12px 0}button{padding:9px 18px;background:var(--secondary);color:var(--foreground);border:1px solid var(--border);border-radius:var(--radius,8px);cursor:pointer}p,details{line-height:1.55}a{color:var(--primary)}.credit{font-size:11px;color:var(--muted-foreground)}@media(max-width:500px){.wrap{max-width:100%}}</style></head><body><div class="wrap"><img id="slide"><nav><button onclick="go(-1)">← Previous</button><span id="count"></span><button onclick="go(1)">Next →</button></nav><p class="credit">Draft CG-004 v0.3 · Cover photo by <a href="https://unsplash.com/@thephotographermom?utm_source=ace_digital_labs_content&utm_medium=referral">Shashi Chaturvedula</a> on <a href="https://unsplash.com/photos/cooked-rice-with-green-peas-and-carrots-on-stainless-steel-bowl-oYvZ-stypr4?utm_source=ace_digital_labs_content&utm_medium=referral">Unsplash</a>. Cover is food inspiration. Slides 2–4 use AI-generated serving suggestions, not photographed or tested recipes.</p><details><summary>Read draft caption</summary><p>CAPTION</p></details></div><script>const slides=SLIDES;let i=1;function go(n){i=(i+n+slides.length)%slides.length;document.getElementById('slide').src='data:image/png;base64,'+slides[i];document.getElementById('count').textContent=(i+1)+' / '+slides.length;}go(0)</script></body></html>'''.replace('SLIDES',json.dumps(slides)).replace('CAPTION',html.escape(caption).replace('\n','<br>'))
(P/'review.html').write_text(viewer)
print('Created 5 PNG slides, contact sheet, caption, accessibility copy and review viewer.')
