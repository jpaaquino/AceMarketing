from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import random, math, json, base64, html
P=Path(__file__).resolve().parent.parent
O=P/'exports'; O.mkdir(exist_ok=True)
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
def bowl(cx,cy,soup=False):
 # Original stylized food diagram. No measured portions are represented.
 r=random.Random(44 if soup else 20)
 d.ellipse((cx-282,cy-185,cx+282,cy+185),fill='#E7DDC8',outline=green,width=4)
 d.ellipse((cx-251,cy-157,cx+251,cy+157),fill=orange if soup else '#E9DAB9',outline=green,width=2)
 for i in range(165):
  x=r.uniform(-228,228);y=r.uniform(-135,135)
  if (x/228)**2+(y/135)**2>1:continue
  if soup:
   if i%4==0:d.ellipse((cx+x-11,cy+y-6,cx+x+11,cy+y+6),fill=cream)
   elif i%3==0:d.polygon([(cx+x,cy+y-12),(cx+x+14,cy+y),(cx+x,cy+y+12),(cx+x-7,cy+y)],fill='#67804C')
  elif x<0 and y<40:d.ellipse((cx+x-9,cy+y-4,cx+x+9,cy+y+4),fill='#FAF4E4')
  elif x>0 and y<35:d.ellipse((cx+x-12,cy+y-8,cx+x+12,cy+y+8),fill='#4B302A')
  elif x<20:d.ellipse((cx+x-7,cy+y-6,cx+x+7,cy+y+6),fill='#DAA136')
  else:d.rectangle((cx+x-8,cy+y-7,cx+x+8,cy+y+7),fill=orange)
 if soup:
  for off in [-75,0,75]:d.arc((cx+off-12,cy-254,cx+off+25,cy-195),70,260,fill=cream,width=3)
def pita(cx,cy):
 d.ellipse((cx-310,cy-170,cx+310,cy+170),fill='#D8DCC8',outline=green,width=3)
 r=random.Random(13)
 for off in [-140,130]:
  x=cx+off
  d.pieslice((x-140,cy-120,x+140,cy+145),0,180,fill='#D4A56C',outline=green,width=3)
  d.ellipse((x-137,cy-25,x+137,cy+40),fill='#8B7045',outline=green,width=3)
  for k in range(24):
   xx=x+r.randint(-112,112);yy=cy+r.randint(-15,22)
   d.line((xx,yy,xx+25,yy-13),fill='#DFE2AD' if k%2 else '#884B68',width=7)
  for k in range(15):
   xx=x+r.randint(-112,112);yy=cy+r.randint(-10,22)
   d.ellipse((xx-9,yy-8,xx+9,yy+8),fill='#E5BD7B',outline='#A47A4C',width=1)
  d.arc((x-117,cy-96,x+117,cy+125),12,168,fill='#B98B56',width=3)
base(1)
text(74,178,'Too tired\nto cook?',119,green,True)
text(79,480,'Keep these 3 dinners on standby.',35,green)
photo=Image.open(P/'assets/food-bowl.jpg')
im.paste(ImageOps.fit(photo,(1080,645),centering=(.5,.52)),(0,594));d=ImageDraw.Draw(im)
d.rectangle((74,1008,598,1269),fill=green)
text(107,1045,'A little less\n“what’s for dinner?”',47,cream,True)
text(109,1186,'3 IDEAS  +  A SHOPPING LIST  →',23,cream)
save(1)
base(2)
text(74,175,'01  /  MICROWAVE',23,orange)
text(74,228,'The cupboard\nrice bowl.',83,green,True)
bowl(525,635)
text(74,861,'RICE POUCH  +  CANNED BLACK BEANS',29,green)
text(74,912,'FROZEN CORN  +  SALSA',29,green)
d.line((74,977,972,977),fill=green,width=1)
text(74,1011,wrap('Drain and rinse the beans. Heat the rice and corn as directed on their packs. Warm the beans, combine, and spoon over salsa.',34,874),34)
text(74,1225,'A bowl, a microwave, and pantry staples.',29,orange,True,True)
save(2)
base(3,orange,cream)
text(74,175,'02  /  NO STOVE',23,cream)
text(74,228,'The crunchy\nchickpea pita.',83,cream,True)
pita(525,650)
text(74,861,'CANNED CHICKPEAS  +  HUMMUS',29,cream)
text(74,912,'READY-TO-EAT SLAW  +  PITA',29,cream)
d.line((74,977,972,977),fill=cream,width=1)
text(74,1011,wrap('Drain and rinse the chickpeas, then roughly mash with hummus. Tuck into pita with ready-to-eat bagged slaw.',34,874),34,cream)
text(74,1225,'Crunch included. Chopping optional.',29,cream,True,True)
save(3)
base(4,green,cream)
text(74,175,'03  /  ONE POT',23,pale)
text(74,228,'The pantry\ntomato soup.',83,cream,True)
bowl(525,655,True)
text(74,861,'CANNED WHITE BEANS  +  DICED TOMATOES',28,cream)
text(74,912,'FROZEN SPINACH  +  TOAST',29,cream)
d.line((74,977,972,977),fill=cream,width=1)
text(74,1011,wrap('Simmer drained beans, tomatoes and spinach with a splash of water. Follow the spinach pack’s cooking directions. Season to taste; serve with toast.',34,874),34,cream)
text(74,1237,'Make it thicker by mashing some of the beans.',28,pale,True,True)
save(4)
base(5)
text(74,175,'FOR YOUR NEXT GROCERY RUN',23,orange)
text(74,234,'Your backup\ndinner shelf.',86,green,True)
text(74,475,'Pick one dinner. Start with what you have.',32,green)
left=['Rice pouches','Canned black beans','Canned chickpeas','Canned white beans','Canned diced tomatoes','Pita + bread']
right=['Frozen corn','Frozen spinach']
text(74,583,'PANTRY / BREAD',23,orange)
for i,t in enumerate(left):
 y=638+i*62;d.rectangle((75,y+9,94,y+28),outline=green,width=2);text(113,y,t,29)
text(590,583,'FREEZER',23,orange)
for i,t in enumerate(right):
 y=638+i*62;d.rectangle((590,y+9,609,y+28),outline=green,width=2);text(628,y,t,29)
text(590,826,'FRIDGE',23,orange)
for i,t in enumerate(['Hummus','Ready-to-eat slaw','Salsa*']):
 y=881+i*62;d.rectangle((590,y+9,609,y+28),outline=green,width=2);text(628,y,t,29)
text(74,1081,'*Store salsa as directed on the jar.',23,green)
d.rectangle((74,1158,972,1277),fill=green)
text(106,1192,'Save this for a low-energy evening.',34,cream,True)
save(5)
thumbs=[]
for n in range(1,6):
 a=Image.open(O/f'slide-{n:02}.png');assert a.size==(1080,1440);a.thumbnail((324,432));thumbs.append(a)
sheet=Image.new('RGB',(1012,904),'#DDD8CD')
for i,a in enumerate(thumbs):sheet.paste(a,(10+(i%3)*334,10+(i//3)*452))
sheet.save(O/'contact-sheet.png')
caption='For the evenings when cooking feels like one task too many. Pick one to keep on standby. What’s your go-to backup dinner?\n\nMeal combinations are flexible ideas; adjust amounts to your appetite. Cover photo is food inspiration, not a photo of these recipes. Photo: Shashi Chaturvedula / Unsplash.'
(P/'caption.md').write_text('# CG-004 caption — draft v0.1\n\n'+caption+'\n')
(O/'caption.txt').write_text(caption+'\n')
alts=['Cream and forest-green cover: Too tired to cook? Keep these 3 dinners on standby. Warm stock food photograph.','Rice bowl idea: rice pouch, canned black beans, frozen corn and salsa; original illustrated bowl and preparation instructions.','Terracotta slide: chickpeas, hummus, ready-to-eat slaw and pita. Original illustration of two pita pockets and assembly instructions.','Forest-green slide: white beans, diced tomatoes, frozen spinach and toast. Original soup illustration and cooking instructions.','Shopping checklist grouped into pantry/bread, freezer and fridge, ending with Save this for a low-energy evening.']
(O/'accessibility.txt').write_text('\n\n'.join(f'{i+1}. {a}' for i,a in enumerate(alts)))
# Self-contained review viewer; attribution links are present alongside the photo preview.
slides=[base64.b64encode((O/f'slide-{i:02}.png').read_bytes()).decode() for i in range(1,6)]
viewer='''<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;color:var(--foreground);font:14px var(--font-sans,Arial)}.wrap{max-width:460px;margin:auto}img{width:100%;display:block}nav{display:flex;justify-content:space-between;align-items:center;margin:12px 0}button{padding:9px 18px;background:var(--secondary);color:var(--foreground);border:1px solid var(--border);border-radius:var(--radius,8px);cursor:pointer}p,details{line-height:1.55}a{color:var(--primary)}.credit{font-size:11px;color:var(--muted-foreground)}@media(max-width:500px){.wrap{max-width:100%}}</style></head><body><div class="wrap"><img id="slide"><nav><button onclick="go(-1)">← Previous</button><span id="count"></span><button onclick="go(1)">Next →</button></nav><p class="credit">Draft CG-004 · Photo by <a href="https://unsplash.com/@thephotographermom?utm_source=ace_digital_labs_content&utm_medium=referral">Shashi Chaturvedula</a> on <a href="https://unsplash.com/photos/cooked-rice-with-green-peas-and-carrots-on-stainless-steel-bowl-oYvZ-stypr4?utm_source=ace_digital_labs_content&utm_medium=referral">Unsplash</a>. Food inspiration; recipe slides use original illustrations.</p><details><summary>Read draft caption</summary><p>CAPTION</p></details></div><script>const slides=SLIDES;let i=0;function go(n){i=(i+n+slides.length)%slides.length;document.getElementById('slide').src='data:image/png;base64,'+slides[i];document.getElementById('count').textContent=(i+1)+' / '+slides.length;}go(0)</script></body></html>'''.replace('SLIDES',json.dumps(slides)).replace('CAPTION',html.escape(caption).replace('\n','<br>'))
(P/'review.html').write_text(viewer)
print('Created 5 PNG slides, contact sheet, caption, accessibility copy and review viewer.')
