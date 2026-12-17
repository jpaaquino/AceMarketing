"""Original educational diagrams; local Pillow rendering, no AI/API calls."""
from pathlib import Path
import json, hashlib, zipfile
from PIL import Image, ImageDraw, ImageFont
BASE=Path(__file__).resolve().parents[1]
FONT='/System/Library/Fonts/Avenir Next.ttc'
W,H=1080,1920
BG='#F7F4EB'; INK='#142F3A'; BLUE='#0564B9'; PALE='#E1EDF4'; GOLD='#FFB447'; WHITE='#FFFFFF'
def f(n,bold=False): return ImageFont.truetype(FONT,n,index=0 if bold else 7)
def render(id):
 p=BASE/'content'/id; data=json.loads((p/'source/carousel.json').read_text()); out=p/'exports'; out.mkdir(exist_ok=True)
 imgs=[]; bounds=[]; alts=[]
 for n,s in enumerate(data['slides'],1):
  dark=n==5; bg=INK if dark else BG; fg=BG if dark else INK
  im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
  def txt(x,y,text,size=36,bold=False,color=None):
   for i,line in enumerate(text.split('\n')):
    yy=y+i*size*1.3; b=d.textbbox((x,yy),line,font=f(size,bold),anchor='lt')
    assert b[2]<=980 and b[3]<=1700,(id,n,line,b)
    d.text((x,yy),line,font=f(size,bold),fill=color or fg,anchor='lt');bounds.append({'slide':n,'text':line,'bounds':list(b)})
  def rect(xy,fill): d.rounded_rectangle(xy,radius=24,fill=fill)
  d.rectangle((86,174,142,180),fill=GOLD if dark else BLUE)
  txt(160,155,'FOOD, EXPLAINED',24,True)
  txt(86,265,s['headline'],76,True)
  mode=s['diagram']; extra=''
  if mode=='cover':
   if id=='CG-002':
    rect((86,670,920,1120),WHITE);txt(126,720,'Total sugars',39,True);txt(760,720,'12g',47,True,BLUE)
    d.line((126,800,875,800),fill=PALE,width=4)
    txt(126,850,'Includes 6g added sugars',39,True)
    rect((126,950,875,1040),PALE);txt(155,975,'One total. Not two amounts to add.',31,True,BLUE)
    extra='Fictional label: total sugars 12g; includes 6g added sugars.'
   else:
    rect((86,720,920,1130),WHITE);txt(132,775,'20%',160,True,BLUE);txt(565,835,'Daily\nValue',51,True)
    extra='Large 20 percent Daily Value badge.'
   txt(86,1265,s['body'],39)
  elif mode=='label':
   rect((86,620,920,1090),WHITE);txt(126,675,'Nutrition Facts',58,True)
   d.line((126,765,875,765),fill=INK,width=8)
   txt(126,810,'Total Sugars',40,True);txt(765,810,'12g',40,True)
   rect((116,895,890,1005),PALE);txt(140,927,'Includes 6g Added Sugars',38,True,BLUE)
   txt(86,1190,s['body'],31);txt(86,1300,'That line describes part of the total.',36)
   extra='Original simplified fictional panel: total sugars 12g, includes 6g added sugars. Added-sugars row highlighted.'
  elif mode=='parts':
   txt(86,640,'12g TOTAL SUGARS',34,True,BLUE)
   for x,c in [(86,BLUE),(503,GOLD)]: rect((x,750,x+397,1010),c)
   txt(123,790,'6g',92,True,WHITE);txt(123,920,'added sugars',32,True,WHITE)
   txt(535,790,'6g',92,True,INK);txt(530,920,'naturally occurring',28,True,INK)
   txt(86,1160,s['body'],33)
   extra='Two equal blocks sum to 12g: 6g added sugars and 6g naturally occurring sugars, fictional example.'
  elif mode=='total':
   rect((86,690,920,1110),PALE);txt(132,735,'12g',160,True,BLUE);txt(132,945,'TOTAL SUGARS',43,True,BLUE)
   txt(86,1220,s['body'],37);extra='12g total sugars, fictional example. No extra addition.'
  elif mode=='reference':
   txt(86,620,s['body'],35)
   rect((86,880,920,1140),WHITE);txt(126,930,'20% DV',76,True,BLUE)
   for j in range(10):rect((128+j*72,1050,188+j*72,1098),BLUE if j<2 else PALE)
   txt(86,1280,'20 out of 100 parts of that reference.',34)
   extra='Ten-block reference bar with two blocks filled: 20 percent of a nutrient daily reference.'
  elif mode=='guide':
   txt(86,560,s['body'],35)
   for y,num,lab in [(710,'5% or less','LOW'),(1005,'20% or more','HIGH')]:
    rect((86,y,920,y+245),WHITE);txt(126,y+42,num,65,True,BLUE);txt(126,y+148,lab+' per serving',35,True)
   txt(86,1390,'General FDA guide • not a food rating',30)
   extra='General guide for an individual nutrient per serving: 5 percent DV or less is low; 20 percent or more is high.'
  elif mode=='compare':
   for y,lab in [(690,'FIBER'),(920,'SODIUM')]:
    rect((86,y,920,y+190),WHITE);txt(126,y+50,lab,43,True);txt(565,y+50,'20% DV',55,True,BLUE)
   txt(86,1210,s['body'],33);txt(86,1405,'Illustrative percentages • not a real product',26)
   extra='Separate fiber and sodium examples both show 20 percent DV; their reference values differ.'
  else:
   rect((86,690,920,1090),'#29434E');txt(128,755,'01   READ THE SERVING',34,True,GOLD)
   txt(128,890,'02   CHECK THE LABEL',34,True,GOLD)
   txt(86,1190,s['body'],34)
   extra='Two-step reminder to read the serving and check the label.'
  txt(86,1505,'US label guide • FDA source in caption',25,color='#B8CDD5' if dark else '#50656C')
  txt(86,1604,'calorie genius',25,True);txt(820,1604,f'{n:02} / 05',25)
  im.save(out/f'slide-{n:02}.png',optimize=True);imgs.append(im)
  alts.append(f'Slide {n}: '+s['headline'].replace('\n',' ')+'. '+s['body'].replace('\n',' ')+' '+extra)
 sheet=Image.new('RGB',(1116,1336),'#E3E6E3');sd=ImageDraw.Draw(sheet);sd.text((24,14),f'{id} • Review draft v0.1',font=f(24,True),fill=INK)
 for i,im in enumerate(imgs):sheet.paste(im.resize((342,608),Image.Resampling.LANCZOS),(24+(i%3)*366,64+(i//3)*632))
 sheet.save(out/'preview.png');(out/'caption.txt').write_text(data['caption']+'\n');(out/'accessibility.txt').write_text('\n\n'.join(alts)+'\n')
 (p/'QA.json').write_text(json.dumps({'dimensions':[W,H],'slides':len(imgs),'text_bounds_checked':True,'visual_review':'pending','native_tiktok_preview':False,'approved':False,'text_boxes':bounds,'media':[{'file':f'slide-{i:02}.png','sha256':hashlib.sha256((out/f'slide-{i:02}.png').read_bytes()).hexdigest()} for i in range(1,6)]},indent=2)+'\n')
for id in ['CG-002','CG-003']:render(id)
print('Rendered CG-002 and CG-003, five slides each.')
