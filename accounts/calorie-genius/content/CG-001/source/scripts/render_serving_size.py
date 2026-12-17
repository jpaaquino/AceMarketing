"""Render CGC001 locally. All illustrations and layout are code-native."""
from pathlib import Path
from functools import lru_cache
import json
import shutil
import zipfile
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output' / 'CGC001'
W, H, SCALE = 1080, 1920, 2
CREAM = '#F7F4EB'
INK = '#142F3A'
BLUE = '#0564B9'
PALE = '#E1EDF4'
ORANGE = '#FFB447'
MUTED = '#50656C'
WHITE = '#FFFFFF'
FONT = '/System/Library/Fonts/Avenir Next.ttc'
text_boxes = []

@lru_cache(None)
def font(size, weight='regular'):
    return ImageFont.truetype(FONT, int(size*SCALE), index={'regular':7,'medium':5,'demi':2,'bold':0,'heavy':8}[weight])

def box(coords):
    return tuple(round(x*SCALE) for x in coords)

class Slide:
    def __init__(self, number, dark=False):
        self.number = number
        self.dark = dark
        self.im = Image.new('RGB', (W*SCALE, H*SCALE), INK if dark else CREAM)
        self.d = ImageDraw.Draw(self.im)
        self.fg = CREAM if dark else INK
        self.rect((86,174,142,180), ORANGE if dark else BLUE)
        self.text(160,155,'FOOD, EXPLAINED',24,'demi',self.fg)
        self.text(86,1604,'calorie genius',25,'demi',self.fg)
        self.text(820,1604,f'{number:02d} / 06',25,'medium',self.fg)
        for i in range(6):
            self.rect((86+i*140,1668,204+i*140,1672), ORANGE if i == number-1 else ('#39515A' if dark else '#D5DCD9'))

    def rect(self, xy, fill, radius=0, outline=None, width=1):
        self.d.rounded_rectangle(box(xy), radius=radius*SCALE, fill=fill, outline=outline, width=width*SCALE)

    def line(self, xy, fill=INK, width=2):
        self.d.line(box(xy),fill=fill,width=width*SCALE)

    def text(self,x,y,value,size=40,weight='regular',fill=None,max_width=830):
        f=font(size,weight)
        for j,row in enumerate(value.split('\n')):
            yy=y+j*size*1.24
            bounds=self.d.textbbox((x*SCALE,yy*SCALE),row,font=f,anchor='lt')
            if bounds[2] > (x+max_width)*SCALE or bounds[2] > 1000*SCALE:
                raise ValueError(f'Slide {self.number}: text too wide: {row}')
            if bounds[3] > H*SCALE:
                raise ValueError(f'Slide {self.number}: text too tall: {row}')
            self.d.text((x*SCALE,yy*SCALE),row,font=f,fill=fill or self.fg,anchor='lt')
            text_boxes.append({'slide':self.number,'text':row,'bounds':[round(b/SCALE,1) for b in bounds]})

    def title(self, value, size=76):
        self.text(86,265,value,size,'bold')

    def chip(self,x,y,label,fill=ORANGE,text_fill=INK):
        width=self.d.textlength(label,font=font(24,'bold'))/SCALE+40
        self.rect((x,y,x+width,y+48),fill,24)
        self.text(x+20,y+11,label,24,'bold',text_fill)

    def cracker(self,x,y,r=46,rotation=0):
        tile=Image.new('RGBA',(r*5*SCALE,r*5*SCALE),(0,0,0,0))
        d=ImageDraw.Draw(tile)
        c=r*2.5*SCALE
        d.rounded_rectangle((c-r*SCALE,c-r*SCALE,c+r*SCALE,c+r*SCALE),radius=12*SCALE,fill='#E8B76E',outline='#B98140',width=3*SCALE)
        for dx in [-0.45,0,0.45]:
            for dy in [-0.45,0,0.45]:
                px,py=c+dx*r*SCALE,c+dy*r*SCALE
                d.ellipse((px-2*SCALE,py-2*SCALE,px+2*SCALE,py+2*SCALE),fill='#B98140')
        tile=tile.rotate(rotation,resample=Image.Resampling.BICUBIC)
        self.im.paste(tile,(round(x*SCALE-c),round(y*SCALE-c)),tile)

    def save(self):
        im=self.im.resize((W,H),Image.Resampling.LANCZOS)
        im.save(OUT/'png'/f'{self.number:02d}.png',optimize=True)
        im.save(OUT/'upload-jpg'/f'{self.number:02d}.jpg',quality=96,subsampling=0)
        return im

def render():
    for folder in ['png','upload-jpg']:
        (OUT/folder).mkdir(parents=True,exist_ok=True)
    slides=[]

    s=Slide(1)
    s.title('150 calories.',104)
    s.text(86,405,'For the whole bag?',65,'demi')
    # Fictional snack bag, drawn from scratch.
    s.d.polygon([box(p) for p in [(298,615),(755,615),(724,720),(772,1206),(282,1206),(326,720)]],fill=BLUE)
    s.rect((298,615,755,641),'#044A8B')
    s.rect((282,1188,772,1210),'#044A8B')
    for x in range(311,745,16):
        s.line((x,617,x,637),'#488BCB',2)
    s.text(374,695,'CRACKERS',42,'heavy',WHITE)
    s.text(399,753,'A LABEL EXAMPLE',19,'demi',WHITE)
    s.cracker(454,891,66,-17)
    s.cracker(575,882,66,12)
    s.rect((360,1000,691,1151),WHITE,16)
    s.text(390,1024,'150',80,'heavy',INK)
    s.text(575,1046,'calories',23,'demi',INK)
    s.text(390,1110,'PER SERVING',20,'bold',BLUE)
    s.chip(673,921,'WAIT…')
    s.text(86,1293,'Check what the number refers to.',38,'medium')
    s.text(86,1355,'The serving count tells the rest.',38,'demi',BLUE)
    s.line((702,1377,744,1377),BLUE,3)
    s.line((730,1364,744,1377,730,1390),BLUE,3)
    s.text(86,1470,'Illustrative packaging • US label example',25,'regular',MUTED)
    slides.append(s.save())

    s=Slide(2)
    s.title('Read these\ntwo lines first.')
    s.rect((86,526,922,1160),WHITE,25)
    s.text(124,567,'Nutrition Facts',59,'heavy')
    s.line((124,649,884,649),INK,10)
    s.rect((110,676,898,746),PALE,10)
    s.text(129,694,'4 servings per container',35,'demi')
    s.rect((110,762,898,845),'#FFF0D7',10)
    s.text(129,788,'Serving size',34,'bold')
    s.text(585,788,'12 crackers (28g)',30,'demi',max_width=300)
    s.line((124,875,884,875),INK,12)
    s.text(129,904,'Amount per serving',27,'demi')
    s.text(129,960,'Calories',53,'heavy')
    s.text(683,944,'150',89,'heavy',max_width=210)
    s.line((124,1062,884,1062),INK,5)
    s.text(129,1092,'SIMPLIFIED EXAMPLE • NOT A REAL PRODUCT',22,'medium',MUTED)
    s.text(86,1215,'150 calories refers to\n12 crackers (28g).',43,'bold')
    s.text(86,1350,'This bag contains four of those servings.',35,'regular')
    s.text(86,1450,'Some labels also give a per-package total.\nCheck which column you are reading.',29,'medium',MUTED)
    slides.append(s.save())

    s=Slide(3,True)
    s.title('The whole bag\nis four servings.')
    s.text(86,515,'For our example label:',34,'medium','#B8CDD5')
    for i in range(4):
        x=86+i*212
        s.rect((x,632,x+193,900),'#29434E',20)
        s.text(x+25,665,'1 serving',27,'bold',CREAM,max_width=155)
        s.text(x+26,720,'12 crackers',24,'medium','#B8CDD5',max_width=155)
        s.text(x+62,758,'(28g)',24,'medium','#B8CDD5',max_width=110)
        s.text(x+48,808,'150',42,'bold',ORANGE,max_width=145)
        s.text(x+52,863,'calories',22,'medium',CREAM,max_width=135)
    s.text(86,953,'150 × 4 =',72,'demi')
    s.text(86,1070,'600',173,'heavy',ORANGE)
    s.text(503,1136,'calories in this\nexample bag',36,'demi',CREAM,max_width=360)
    s.text(86,1330,'Calories per serving\n× servings eaten = calories eaten',36,'medium')
    s.text(86,1475,'Illustrative numbers, calculated from the label.',25,'regular','#B8CDD5')
    slides.append(s.save())

    s=Slide(4)
    s.title('Eating a different\namount?',72)
    s.text(86,501,'Use the same units to find your servings.',34,'regular')
    s.chip(86,598,'EXAMPLE: YOU EAT 42g')
    s.rect((86,695,922,972),WHITE,24)
    s.text(124,739,'42g ÷ 28g',72,'bold')
    s.text(124,846,'= 1.5 servings',57,'demi',BLUE)
    s.text(86,1035,'Then use calories per serving:',34,'medium')
    s.rect((86,1120,922,1296),PALE,24)
    s.text(124,1168,'150 × 1.5 = 225',65,'bold',BLUE)
    s.text(86,1364,'That portion has 225 calories\nbased on this example label.',37,'medium')
    s.text(86,1485,'42g eaten ÷ 28g per serving = 1.5 servings',25,'regular',MUTED)
    slides.append(s.save())

    s=Slide(5)
    s.title('Serving size\nisn’t a target.')
    s.rect((86,595,922,1100),PALE,28)
    s.text(130,652,'It tells you what amount\nthe label describes.',53,'bold',BLUE,max_width=750)
    s.line((130,826,870,826),'#A9C5D7',2)
    s.text(130,881,'It doesn’t tell you how\nmuch you should eat.',49,'medium',INK,max_width=750)
    s.text(86,1200,'Your portion can be smaller or larger.',38,'demi')
    s.text(86,1271,'Match the calculation to the amount\nyou actually eat.',37,'regular')
    s.text(86,1475,'Source: FDA • Serving Size on the Nutrition Facts Label',24,'regular',MUTED)
    slides.append(s.save())

    s=Slide(6,True)
    s.title('Your next label\ncheck:')
    rows=[('01','Check the serving size.','What amount does one serving mean?'),
          ('02','Check the calorie column.','Per serving or per package?'),
          ('03','Match it to your portion.','Scale per-serving values to what you eat.')]
    for i,(num,title,sub) in enumerate(rows):
        y=593+i*221
        s.text(86,y,num,37,'bold',ORANGE)
        s.text(172,y,title,38,'demi',CREAM,max_width=755)
        s.text(172,y+69,sub,29,'regular','#B8CDD5',max_width=755)
        s.line((86,y+160,922,y+160),'#39515A',2)
    s.chip(86,1325,'SAVE FOR YOUR NEXT GROCERY SHOP')
    s.text(86,1433,'Based on FDA guidance for US Nutrition Facts labels.\nLabel formats vary by country.',26,'regular','#B8CDD5')
    slides.append(s.save())

    preview=Image.new('RGB',(1116,1336),'#E3E6E3')
    d=ImageDraw.Draw(preview)
    d.text((24,14),'CGC001 • Serving sizes • Review copy',font=ImageFont.truetype(FONT,24,index=2),fill=INK)
    for i,im in enumerate(slides):
        thumb=im.resize((342,608),Image.Resampling.LANCZOS)
        preview.paste(thumb,(24+(i%3)*366,64+(i//3)*632))
    preview.save(OUT/'preview.png',optimize=True)
    for name in ['caption.txt','title.txt','brief.json']:
        shutil.copy2(ROOT/'posts'/'CGC001'/name,OUT/name)
    source=json.loads((OUT/'brief.json').read_text())
    (OUT/'sources.txt').write_text('\n\n'.join(x['url']+'\n'+x['supports'] for x in source['sources'])+'\n\nAll food amounts and calorie values are invented teaching examples.\n')
    (OUT/'START-HERE.txt').write_text('CGC001 — 150 calories… for the whole bag?\n\nReview preview.png. Upload only upload-jpg/01.jpg through 06.jpg as ONE photo carousel, in numerical order. PNG originals are also included. Do not upload preview.png.\n\nCopy title.txt and caption.txt into TikTok. Check the native preview for slide order, readable text and interface overlap. This export has not been tested in the live TikTok upload interface. If your desktop interface does not accept photo posts, transfer the six images to your phone and select Photo mode in TikTok.\n\nThis is an educational draft for your review, not scheduled or published. No paid API or generated photo assets were used. Sources and the fictional-example details are included.\n')
    qa={'slides':len(slides),'size':[W,H],'color_mode':'RGB','all_images_decodable':True,'text_bounds_checked':True,'live_tiktok_preview_checked':False,'text_boxes':text_boxes}
    for folder,ext in [('png','png'),('upload-jpg','jpg')]:
        for p in sorted((OUT/folder).glob(f'*.{ext}')):
            with Image.open(p) as im:
                im.load()
                assert im.size==(W,H) and im.mode=='RGB'
    assert 28*4==112 and 150*4==600 and 42/28==1.5 and 150*1.5==225
    (OUT/'qa.json').write_text(json.dumps(qa,indent=2)+'\n')
    archive=OUT/'CGC001-tiktok.zip'
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(OUT.rglob('*')):
            if p.is_file() and p!=archive:
                z.write(p,p.relative_to(OUT))
    print(json.dumps({'output':str(OUT),'slides':6,'archive':str(archive),'archive_mb':round(archive.stat().st_size/1e6,2)}))

if __name__=='__main__':
    render()
