"""Render the rice portion study with Pillow, FFmpeg and licensed instrumental music."""
import math
import subprocess
import sys
import tempfile
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ITEM = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ITEM.parents[1] / 'batches/2026-12-14-to-20/source'))
from soundtrack import make_soundtrack

PHOTO = ITEM.parent / 'CG-007/assets/rice.png'
DEST = ITEM / 'exports/cooked-rice.mp4'
W, H, FPS, SECONDS = 1080, 1920, 30, 16
PAPER = '#F6EEDB'
FOREST = '#123D32'
MINT = '#DEEDAF'
WHITE = '#FFFBEF'
CLAY = '#AB482C'
RULE = '#A4A78C'
FONTS = Path('/System/Library/Fonts')
RESAMPLE = Image.Resampling.LANCZOS



@lru_cache(maxsize=160)
def font(size, style='regular'):
    path, index = {
        'regular': (FONTS / 'Avenir Next.ttc', 5),
        'bold': (FONTS / 'Avenir Next.ttc', 0),
        'display': (FONTS / 'Supplemental/Georgia.ttf', 0),
        'italic': (FONTS / 'Supplemental/Georgia Italic.ttf', 0),
        'numbers': (FONTS / 'Avenir Next Condensed.ttc', 2),
    }[style]
    return ImageFont.truetype(str(path), size, index=index)


def write(im, x, y, value, size, color, style='regular', anchor='lt'):
    ImageDraw.Draw(im).text((round(x), round(y)), value, font=font(size, style),
                            fill=color, anchor=anchor, stroke_width=0)


def ease(x):
    x = max(0.0, min(1.0, x))
    return x*x*(3-2*x)


def progress(t, start, end):
    return ease((t-start)/(end-start))


def surface(color):
    base = Image.new('RGB', (W, H), color)
    grain = Image.effect_noise((W//2, H//2), 9).resize((W, H))
    texture = ImageOps.colorize(grain, '#7C705E', '#FFFDF0')
    return Image.blend(base, texture, .034)


paper = surface(PAPER)
green = surface(FOREST)
source = Image.open(PHOTO).convert('RGB')


def bowl_from(box):
    # Bounds are in a 340-by-227 reference view of the registered illustration.
    crop = source.crop(tuple(round(a * (source.width/340 if i%2==0 else source.height/227))
                             for i, a in enumerate(box))).resize((600, 600), RESAMPLE)
    alpha = Image.new('L', crop.size)
    ImageDraw.Draw(alpha).ellipse((2, 2, 598, 598), fill=255)
    crop.putalpha(alpha.filter(ImageFilter.GaussianBlur(2)))
    return crop


bowls = {
    'dry': bowl_from((35, 44, 168, 183)),
    'cooked': bowl_from((173, 41, 308, 181))
}


@lru_cache(maxsize=140)
def plate(kind, diameter):
    pad = round(diameter*.08)
    size = diameter+2*pad
    sh = Image.new('L', (size, size))
    ImageDraw.Draw(sh).ellipse((pad+3, pad+8, pad+diameter+3, pad+diameter+11), fill=95)
    shadow = Image.new('RGBA', sh.size, '#23271D')
    shadow.putalpha(sh.filter(ImageFilter.GaussianBlur(max(2, pad//3))))
    shadow.alpha_composite(bowls[kind].resize((diameter, diameter), RESAMPLE), (pad, pad))
    return shadow


def place(im, kind, x, y, diameter):
    dia = 2*round(diameter/2)
    tile = plate(kind, dia)
    im.paste(tile, (round(x-tile.width/2), round(y-tile.height/2)), tile)


def mast(im, light):
    color = MINT if light else FOREST
    draw = ImageDraw.Draw(im)
    for x, y, w in [(82,177,6),(93,167,6),(104,158,6)]:
        draw.rounded_rectangle((x,y,x+w,189),radius=3,fill=color)
    write(im, 126, 161, 'Calorie Genius', 31, WHITE if light else FOREST, 'bold')


def line(im, x1, y1, x2, y2, color, width=2):
    ImageDraw.Draw(im).line((round(x1), round(y1), round(x2), round(y2)), fill=color, width=width)


def small(im, x, y, string, color):
    write(im, x, y, string, 29, color, 'bold')


# Quiet tactile linework around the enlarged hero, like a mechanical scale.
def marks(im, cx, cy, radius, color, time):
    a0 = -135 + 12*math.sin(time*.7)
    for i in range(35):
        a = math.radians(a0+i*5)
        length = 20 if i%5==0 else 8
        line(im,cx+radius*math.cos(a),cy+radius*math.sin(a),
             cx+(radius+length)*math.cos(a),cy+(radius+length)*math.sin(a),color,2)


def opening(t):
    im = green.copy()
    mast(im, True)
    write(im, 78, 280, '150 g cooked.', 124, WHITE, 'display')
    write(im, 80, 427, 'How much dry?', 110, MINT, 'italic')
    dy = progress(t, 0, .8)
    diameter = 712+24*math.sin(min(t,3)*.65)+150*(1-dy)
    x, y = 566+17*math.sin(t*.65)+105*(1-dy), 1008+64*(1-dy)
    marks(im,x,y,diameter/2+27,'#91B29C',t)
    place(im,'cooked',x,y,diameter)
    line(im,83,1452,882,1452,'#83A38F',2)
    write(im,83,1481,'Start with the whole pot.',44,WHITE)
    return im


def batch(t):
    im = paper.copy()
    mast(im, False)
    small(im,82,267,'ONE POT OF PLAIN RICE',CLAY)
    write(im,77,337,'Weigh the batch',94,FOREST,'display')
    write(im,78,450,'before and after.',86,FOREST,'italic')
    dry_in = progress(t,0,.62)
    cooked_in = progress(t,.36,1.27)
    place(im,'dry',275-60*(1-dry_in),842,353)
    place(im,'cooked',722+110*(1-cooked_in),842,380)
    p = progress(t,.23,1.0)
    if p:
        end = 467+44*p
        line(im,466,842,end,842,CLAY,4)
        line(im,end-12,829,end,842,CLAY,4)
        line(im,end-12,855,end,842,CLAY,4)
    wet_weight = round(180+360*progress(t,.55,1.52))
    for x,amount,label in [(275,'180 g','dry'),(722,f'{wet_weight} g','cooked')]:
        write(im,x,1110,amount,92,FOREST,'numbers','mt')
        write(im,x,1224,label,48,CLAY,'italic','mt')
    line(im,82,1396,891,1396,RULE,2)
    write(im,82,1430,'These weights are for this pot.',41,FOREST)
    return im


def portion(t):
    im = green.copy()
    mast(im, True)
    small(im,82,270,'YOUR BOWL',MINT)
    write(im,77,344,'Scoop out',95,WHITE,'display')
    write(im,78,458,'150 g cooked.',102,MINT,'italic')
    cx,cy,radius=490,1010,316
    draw=ImageDraw.Draw(im)
    place(im,'cooked',cx,cy,520)
    # The green arc traces the fraction of the full cooked batch that was served.
    box=(cx-radius,cy-radius,cx+radius,cy+radius)
    draw.ellipse(box,outline='#557A68',width=13)
    p=progress(t,.12,1.45)
    if p:
        draw.arc(box,-90,-90+100*p,fill=MINT,width=17)
        angle=math.radians(-90+100*p)
        ax,ay=cx+(radius-8)*math.cos(angle),cy+(radius-8)*math.sin(angle)
        draw.ellipse((ax-10,ay-10,ax+10,ay+10),fill=WHITE)
    write(im,80,1433,'150 of the 540 cooked grams',48,WHITE,'bold')
    write(im,82,1514,'Your share of this batch.',40,MINT)
    return im


def answer(t):
    im = paper.copy()
    mast(im, False)
    small(im,82,265,'FOR THIS BOWL',CLAY)
    write(im,76,350,'Log the equivalent of',70,FOREST,'display')
    write(im,65,472,'50 g',192,FOREST,'display')
    write(im,77,697,'dry rice.',95,CLAY,'italic')
    write(im,82,815,'About 183 kcal',52,FOREST,'bold')
    place(im,'dry',864+14*math.cos(t*.8),659,298)
    line(im,82,903,898,903,RULE,3)
    write(im,82,981,'180 × (150 ÷ 540) = 50 g',60,FOREST,'numbers')
    write(im,82,1078,'Dry batch × your cooked share',41,FOREST)
    line(im,82,1227,898,1227,RULE,2)
    write(im,82,1323,'In Calorie Genius, log either',46,FOREST,'bold')
    write(im,82,1397,'50 g dry or 150 g cooked.',48,FOREST)
    return im


def frame(t):
    # Masked, left-to-right wipes preserve one continuous direction of movement.
    scenes = [(0,opening),(3.25,batch),(7.2,portion),(10.7,answer)]
    for i in range(len(scenes)-1, -1, -1):
        start, scene = scenes[i]
        if t >= start:
            im = scene(t-start)
            if i and t-start < .24:
                previous_start, previous_scene = scenes[i-1]
                prior = previous_scene(t-previous_start)
                edge = round(W*progress(t,start,start+.24))
                if edge:
                    prior.paste(im.crop((0,0,edge,H)),(0,0))
                    line(prior,edge,0,edge,H,CLAY,4)
                im = prior
            return im


def render():
    DEST.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='cg018-audio-') as tmp:
        audio=Path(tmp)/'motion.wav'
        make_soundtrack(audio, SECONDS, 18)
        proc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo',
            '-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate',str(FPS),'-i','-',
            '-i',str(audio),'-c:v','libx264','-threads','3','-preset','veryfast','-crf','18',
            '-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
            '-vf','scale=out_color_matrix=bt709','-c:a','aac','-b:a','128k','-movflags','+faststart',
            '-shortest',str(DEST)],stdin=subprocess.PIPE)
        try:
            for i in range(FPS*SECONDS):
                proc.stdin.write(frame(i/FPS).tobytes())
        finally:
            proc.stdin.close()
        if proc.wait(): raise SystemExit('FFmpeg failed')
    print(DEST)


if __name__ == '__main__':
    render()
