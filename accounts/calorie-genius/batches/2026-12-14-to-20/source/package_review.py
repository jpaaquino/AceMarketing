"""Bundle all 21 review items into one portable offline HTML player."""
import base64
import hashlib
import html
import io
import json
import mimetypes
import re
import subprocess
from pathlib import Path
from PIL import Image
from design import BATCH,CONTENT,SRC
from editorial import SLIDES,MOTION
from motion import STEPS, STEP_COPY
from soundtrack import CUES, TRACKS

CALENDAR=[[12,18,19],[13,20,21],[14,22,23],[15,24,25],[16,26,27],[17,28,29],[30,31,32]]
TIMES=['Noon','4 p.m.','8 p.m.']
SUNDAY_ALT=['Five ingredients for burrito bowls. One shopping list and one bowl in minutes.',
            'Grocery list: cooked chicken breast, rice, black beans, frozen corn and salsa.',
            'Chicken burrito bowl: 4 oz skinless cooked chicken breast, 1 cup cooked rice, one-third cup each of beans and corn, and 2 tablespoons salsa. Estimated per bowl: 510 kcal, 45 g protein, 68 g carbs and 6 g fat.']
def b64(data):return base64.b64encode(data).decode('ascii')
def poster(path):
    if path.suffix=='.mp4':
        data=subprocess.check_output(['ffmpeg','-loglevel','error','-ss','0.9','-i',str(path),'-frames:v','1','-vf','scale=240:-2','-f','image2pipe','-c:v','mjpeg','-'])
        img=Image.open(io.BytesIO(data))
    else:img=Image.open(path)
    img.thumbnail((240,430));buf=io.BytesIO();img.convert('RGB').save(buf,'JPEG',quality=78,optimize=True)
    return 'data:image/jpeg;base64,'+b64(buf.getvalue())
def details(n,brief,fmt):
    if n<18:
        content=brief.split('## Slides and accessibility copy')[1].split('##')[0]
        return [re.sub(r'\s+',' ',s).strip() for s in re.split(r'(?m)^\d+\. ',content) if s.strip()]
    if n==31:return SUNDAY_ALT
    if n==18:return ['Two bowls illustrate how 180 g dry rice becomes 540 g cooked in this example. A 150 g cooked helping equals 50 g dry and about 183 kcal. In Calorie Genius, log either 50 g dry or 150 g cooked for this batch.']
    if fmt=='Slideshow':
        x=SLIDES[n];sections=[x['title']+' '+x['deck'],x['how']+' '+' '.join(a+' '+b+'.' for a,b in x['steps']),x['end']+' '+x['detail']]
        if 'macros' in x:
            k,p,c,f=x['macros'];sections[-1]+=f' Estimated for the serving: {k} kcal, {p} g protein, {c} g carbs, {f} g fat.'
        return sections
    x = MOTION[n]
    action = x['action']
    if n in STEPS:
        action = ' '.join(label + '. ' + body for (_, label), body in zip(STEPS[n], STEP_COPY[n]))
    return [x['title']+' '+x['deck'], x['beat']+' '+action, x['end']+' '+x.get('value','')+' '+x['take']]
def build():
    posts=[];manifest=[]
    release = BATCH / 'release/metricool.json'
    scheduled = {row['id'] for row in json.loads(release.read_text())} if release.exists() else set()
    for di,day in enumerate(CALENDAR,start=14):
        for slot,n in enumerate(day):
            folder=CONTENT/f'CG-{n:03}';brief=(folder/'brief.md').read_text()
            title=brief.splitlines()[0].split(' · ',1)[1]
            cap=(folder/'caption.md').read_text().strip() if (folder/'caption.md').exists() else re.search(r'\*\*Caption\*\* — (.+)',brief).group(1).strip()
            fmt='Carousel' if n<18 or n==31 else ('Slideshow' if n in SLIDES else 'Video')
            paths=sorted((folder/'exports').glob('slide-*')) if fmt=='Carousel' else list((folder/'exports').glob('*.mp4'))
            assert len(paths)==(3 if n==31 else 2 if n<18 else 1), (n,paths)
            desc=details(n,brief,fmt);p=dict(id=f'CG-{n:03}',day=di,time=TIMES[slot],title=title,caption=cap,format=fmt,
                scheduled=n<18 or folder.name in scheduled,ai=n>=18 and n!=29,descriptions=desc,alt=' '.join(desc),poster=poster(paths[0]))
            if fmt!='Carousel':
                key, offset = CUES[n]
                track = TRACKS[key]
                p['music'] = dict(title=track['title'], artist=track['artist'], start=offset)
                probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames,duration:format=duration','-of','json',str(paths[0])]))
                video=next(s for s in probe['streams'] if s['codec_name']=='h264')
                assert (video['width'],video['height'])==(1080,1920) and any(s['codec_name']=='aac' for s in probe['streams'])
                p['duration']=round(float(probe['format']['duration']))
            files=[];media=[]
            for path in paths:
                raw=path.read_bytes();files.append(dict(file=str(path.relative_to(CONTENT)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()))
                media.append(dict(name=path.name,mime=mimetypes.guess_type(path.name)[0],data=b64(raw)))
            manifest.append({k:v for k,v in p.items() if k not in ('poster','descriptions','alt')}|{'files':files})
            p['media']=media;posts.append(p)
    template=(SRC/'review-template.html').read_text()
    dest=BATCH/'review.html';dest.write_text(template.replace('PAYLOAD',json.dumps(posts,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')))
    (BATCH/'review-manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
    export_inline(posts)
    print(f'{len(posts)} posts; portable gallery {dest.stat().st_size/1e6:.1f} MB')

def export_inline(posts):
    # A lightweight day selector for the conversation. Full-resolution media is in review.html.
    daynames=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
    style="""<style>*{box-sizing:border-box}body{color:var(--foreground);font-family:var(--font-sans)}.tabs{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;margin:0 0 12px}.tabs button{background:var(--secondary);border:1px solid var(--border);border-radius:8px;padding:7px 1px;color:var(--foreground);cursor:pointer;font:inherit;font-size:12px}.tabs button[aria-pressed=true]{background:var(--foreground);color:var(--background)}.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}.grid[hidden]{display:none}figure{margin:0}figure img{display:block;width:100%;aspect-ratio:3/4;object-fit:contain;background:var(--card);border-radius:6px}figcaption{padding:5px 0;font-size:12px;line-height:1.35}.meta{display:block;font-size:11px;color:var(--muted-foreground)}@media(max-width:420px){.grid{gap:5px}.tabs button{font-size:11px}.tabs{gap:2px}}</style>"""
    parts=[style,'<nav class="tabs" aria-label="Day">']
    for i,day in enumerate(daynames):parts.append(f'<button aria-pressed="{str(i==0).lower()}" onclick="day({i})">{day} {14+i}</button>')
    parts.append('</nav>')
    for i in range(7):
        parts.append('<div class="grid"'+(' hidden' if i else '')+'>')
        for p in posts[3*i:3*i+3]:
            title=html.escape(p['title']);badge='scheduled' if p['scheduled'] else 'for approval'
            parts.append(f'<figure><img alt="{title}" src="{p["poster"]}"><figcaption><span class="meta">{p["time"]} ET · {p["format"]}</span>{title}<span class="meta">{badge}</span></figcaption></figure>')
        parts.append('</div>')
    parts.append('<script>function day(i){document.querySelectorAll(".grid").forEach((x,j)=>x.hidden=i!==j);document.querySelectorAll(".tabs button").forEach((x,j)=>x.setAttribute("aria-pressed",String(i===j)))}</script>')
    (BATCH/'week-preview.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><title>Weekly post preview</title>'+''.join(parts)+'</html>')
if __name__=='__main__':build()
