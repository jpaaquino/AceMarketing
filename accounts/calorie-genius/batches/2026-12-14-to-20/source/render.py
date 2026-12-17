"""Generate the fourteen new cuts and cards for the owner's weekly review."""
import argparse
import subprocess
import tempfile
from pathlib import Path

from PIL import Image
from design import (CONTENT, W,H,INK,PAPER,PINE,MINT,CREAM,GRAY,RUST,HAIR,px,new,photo,art,
                    txt,flow,mast,foot,hero,instruction,closer,line,rect,between)
from editorial import SLIDES,MOTION,TIMINGS
from soundtrack import make_soundtrack
from motion import middle,ending,app_frame

FPS=24

def encode(path,duration,audio,frame):
    partial=path.with_name('.'+path.stem+'.partial.mp4')
    cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24',
         '-s','1080x1920','-r',str(FPS),'-i','-','-i',str(audio),'-vf','scale=out_color_matrix=bt709',
         '-c:v','libx264','-threads','3','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',
         '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac',
         '-b:a','160k','-movflags','+faststart','-shortest',str(partial)]
    proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    try:
        for i in range(FPS*duration):
            fr=frame(i/FPS)
            raw=fr if isinstance(fr,bytes) else fr.tobytes()
            proc.stdin.write(raw)
    finally:
        proc.stdin.close()
        status=proc.wait()
    if status:raise RuntimeError('FFmpeg failed')
    partial.replace(path)

def carousel(folder):
    im=new(PAPER,960);photo(im,'D1',(0,0,720,450));mast(im,photo=True);foot(im,485,'BURRITO BOWL')
    flow(im,48,554,'Burrito bowls with five ingredients',62,585,INK,'serif',1.08)
    flow(im,50,750,'One shopping list. One bowl in minutes.',32,558,GRAY)
    im.save(folder/'slide-01.png')
    im=new(PINE,960);mast(im,dark=True);foot(im,148,'GROCERY LIST',True)
    txt(im,49,221,'Five things to buy',52,CREAM,'serif')
    for j,(tag,name) in enumerate([('01','Cooked chicken breast'),('02','Rice'),('03','Black beans'),('04','Frozen corn'),('05','Salsa')]):
        y=321+93*j;line(im,[(52,y),(631,y)],'#728D77',1)
        txt(im,53,y+19,tag,26,MINT,'number');txt(im,127,y+16,name,36,CREAM)
    im.save(folder/'slide-02.png')
    im=new(PAPER,960);photo(im,'D2',(0,0,720,324));mast(im,photo=True)
    foot(im,354,'ONE CHICKEN BURRITO BOWL')
    txt(im,49,414,'Build one bowl.',52,INK,'serif')
    for j,z in enumerate(['4 oz cooked skinless chicken breast','1 cup cooked rice','1/3 cup each black beans and corn','2 tbsp salsa']):
        txt(im,52,500+j*45,z,29,INK)
    line(im,[(52,697),(632,697)],HAIR,2);txt(im,52,717,'ESTIMATED PER BOWL',19,RUST,'bold')
    txt(im,48,751,'510 kcal',54,INK,'serif')
    txt(im,52,830,'45 g protein   ·   68 g carbs   ·   6 g fat',26,INK,'bold')
    im.save(folder/'slide-03.png')

def render(n):
    folder=CONTENT/f'CG-{n:03}'/'exports';folder.mkdir(exist_ok=True,parents=True)
    if n==31:
        carousel(folder);return
    with tempfile.TemporaryDirectory(prefix=f'cg-{n}-edit-') as tmp:
        if n in SLIDES:
            data = SLIDES[n]
            first, last, duration = TIMINGS[n]
            def frame(t):
                if t < first:
                    return hero(data, 1.055 - .055 * between(t, 0, first))
                if t < last:
                    return instruction(data, 1 + .04 * between(t, first, last))
                return closer(data, 1.04 - .04 * between(t, last, duration))
            name='slideshow.mp4'
        else:
            data=MOTION[n];duration=data['dur'];cuts=[0,3.15,7.5 if n in (21,29) else 8.45]
            if n in (21,29):
                def frame(t): return app_frame(n, data, t)
            else:
                end_img=ending(n,data);end_bytes=end_img.tobytes()
                def frame(t):
                    if t<cuts[1]:return hero(data,1.06-.06*between(t,0,cuts[1]))
                    if t<cuts[2]:return middle(n,data,(t-cuts[1])/(cuts[2]-cuts[1]))
                    return end_bytes
            name='video.mp4'
        audio=Path(tmp)/'sound.wav';make_soundtrack(audio,duration,n)
        encode(folder/name,duration,audio,frame)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('ids',type=int,nargs='*')
    for n in parser.parse_args().ids or range(19,33):
        render(n);print(f'CG-{n:03} rendered',flush=True)
