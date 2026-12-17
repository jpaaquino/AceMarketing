"""Artwork components. Coordinates are expressed on the 720-unit editorial grid."""
import math
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

SRC = Path(__file__).resolve().parent
BATCH, CONTENT = SRC.parent, SRC.parents[2] / 'content'
APP = SRC.parents[5] / 'AceCalorieGenius/AceCalorieGenius/output/app-store-creative-2026-09/video'
W, H, S = 720, 1280, 1.5
PAPER, INK, PINE, MINT, RUST = '#F7EEDC','#17382F','#123C32','#DEEFAC','#AC4B2D'
CREAM, HAIR, GRAY = '#FFFAEB','#A6A68D','#49635A'
PALE, SKY, GOLD = '#D5DED0','#9EBFC0','#E4B568'
def px(x): return round(x*S)
def box(b): return tuple(px(v) for v in b)
def clamp(v): return max(0,min(1,v))
def ease(v):
    v=clamp(v)
    return v*v*(3-2*v)
def between(t,a,b): return ease((t-a)/(b-a))
@lru_cache(maxsize=100)
def font(size,style):
    stem,index={'serif':('Supplemental/Georgia.ttf',0),'italic':('Supplemental/Georgia Italic.ttf',0),
                'regular':('Avenir Next.ttc',5),'bold':('Avenir Next.ttc',0),'number':('Avenir Next Condensed.ttc',2)}[style]
    return ImageFont.truetype('/System/Library/Fonts/'+stem,px(size),index=index)
def new(color=PAPER,h=H): return Image.new('RGB',(px(W),px(h)),color)
def rect(im,b,c,rad=0,stroke=None,sw=1):
    ImageDraw.Draw(im).rounded_rectangle(box(b),radius=px(rad),fill=c,outline=stroke,width=max(1,px(sw)))
def ellipse(im,b,c,stroke=None,sw=1):
    ImageDraw.Draw(im).ellipse(box(b),fill=c,outline=stroke,width=max(1,px(sw)))
def line(im,pts,color,w=2):
    ImageDraw.Draw(im).line([box(pt) for pt in pts],fill=color,width=max(1,px(w)),joint='curve')
def polygon(im,pts,color):
    ImageDraw.Draw(im).polygon([box(pt) for pt in pts],fill=color)
def txt(im,x,y,s,size=32,c=INK,style='regular',anchor='lt'):
    ImageDraw.Draw(im).text((px(x),px(y)),s,font=font(size,style),fill=c,anchor=anchor)
def flow(im,x,y,s,size=42,width=590,c=INK,style='regular',leading=1.15):
    f=font(size,style)
    for paragraph in s.split('\n'):
        words=paragraph.split(); row=''
        for word in words:
            trial=(row+' '+word).strip()
            if row and f.getlength(trial)>px(width):
                txt(im,x,y,row,size,c,style);y+=size*leading;row=word
            else: row=trial
        if row:txt(im,x,y,row,size,c,style);y+=size*leading
    return y
def mast(im,photo=False,dark=False):
    if photo:rect(im,(43,98,233,138),PINE,20)
    x=57 if photo else 48
    for j in range(3):rect(im,(x+j*5,118-j*3,x+j*5+2,125),MINT if dark or photo else PINE,1)
    txt(im,x+22,108,'Calorie Genius',20,CREAM if photo or dark else INK,'bold')
def foot(im,y,topic,dark=False):
    line(im,[(52,y),(631,y)],'#6A8A76' if dark else HAIR,1)
    txt(im,53,y+17,topic,18,MINT if dark else RUST,'bold')

@lru_cache(maxsize=24)
def art(key):
    if key=='appfood':
        image=Image.open(APP/'en-frame-1.png').convert('RGB')
        return image.crop(ref_box((24,186,291,333),image))
    if key=='appdiary':
        image=Image.open(APP/'en-frame-15.png').convert('RGB')
        return image.crop(ref_box((17,308,302,472),image))
    img=Image.open(SRC/f'plate-{key[0]}.png').convert('RGB')
    col,row=int(key[1])%2,int(key[1])//2;w,h=img.size
    return img.crop((w*col//2+4,h*row//2+4,w*(col+1)//2-4,h*(row+1)//2-4))

def ref_box(bounds,img):
    return tuple(round(n*img.width/320) for n in bounds)
def photo(im,img,b,zoom=1,center=(.5,.5)):
    if isinstance(img,str):img=art(img)
    x,y,r,bottom=box(b);w,h=r-x,bottom-y
    if zoom>1:
        iw,ih=img.size;dw=iw*(1-1/zoom);dh=ih*(1-1/zoom)
        img=img.crop((dw*center[0],dh*center[1],iw-dw*(1-center[0]),ih-dh*(1-center[1])))
    part=ImageOps.fit(img,(w,h),method=Image.Resampling.BICUBIC,centering=center)
    im.paste(part,(x,y))

def hero(data,zoom=1):
    im=new();photo(im,data['image'],(0,0,W,625),zoom)
    mast(im,photo=True)
    rect(im,(0,610,W,H),PAPER)
    foot(im,650,data['topic'])
    y=flow(im,48,718,data['title'],61,588,INK,'serif',1.08)
    end=flow(im,51,y+26,data['deck'],30,559,GRAY,leading=1.25)
    if end>1130:raise ValueError(('cover overflow',data['title'],end))
    return im

def jar_sequence(im,zoom):
    # Three views let the viewer compare the bottom layer as the jar fills.
    for index, key in enumerate(('F0', 'F1', 'F2')):
        left = 43 + index * 213
        photo(im, key, (left, 302, left + 207, 605),zoom)

def instruction(data, zoom=1):
    im=new();mast(im)
    y=flow(im,49,152,data['how'],51,595,INK,'serif',1.09)
    if y>290:raise ValueError(('how title',data['how'],y))
    if data['how_image']=='jar': jar_sequence(im,zoom)
    else:photo(im,data['how_image'],(0,300,720,620),zoom)
    y=664
    for tag,body in data['steps']:
        line(im,[(52,y),(633,y)],HAIR,1);y+=17
        txt(im,52,y,tag,26,RUST,'bold')
        end=flow(im,195,y,body,28,426,INK,'regular',1.2)
        y=max(y+48,end+12)
    if y>1115:raise ValueError(('instruction overflow',data['how'],y))
    return im

def closer(data, zoom=1):
    im=new(PINE);photo(im,data['end_image'],(0,0,720,342),zoom);mast(im,photo=True)
    foot(im,377,data.get('topic',''),True)
    y=flow(im,47,449,data['end'],55,595,CREAM,'serif',1.09)
    y=flow(im,51,y+26,data['detail'],30,567,CREAM,leading=1.25)
    if 'macros' in data:
        quantities=('100 g wontons · 85 g edamame\n1½ cups broth · sliced scallion' if data['topic']=='FREEZER DINNER'
                    else '200 g potato · 85 g chicken\n1 tbsp Buffalo sauce · 30 g yogurt')
        y=flow(im,52,y+13,quantities,24,576,MINT,'bold',1.25)
        yy=max(y+27,831)
        line(im,[(51,yy),(625,yy)],'#85A38B',1)
        txt(im,52,yy+18,'ESTIMATED PER BOWL' if data['topic']=='FREEZER DINNER' else 'ESTIMATED PER POTATO',18,MINT,'bold')
        k,p,c,f=data['macros'];txt(im,49,yy+57,k+' kcal',62,MINT,'serif')
        txt(im,52,yy+150,f'{p} g protein   ·   {c} g carbs   ·   {f} g fat',26,CREAM,'bold')
        y=yy+184
    if 'note' in data:flow(im,51,y+30,data['note'],22,581,MINT)
    if y>1120:raise ValueError(('end overflow',data['end'],y))
    return im
