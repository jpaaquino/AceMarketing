"""Render the six revised posts in WEEK-001. CG-004 keeps its own renderer."""
from pathlib import Path
from functools import lru_cache
import json
from PIL import Image, ImageDraw, ImageFont, ImageOps

BATCH = Path(__file__).resolve().parents[1]
CONTENT = BATCH.parents[1] / 'content'
FONTS = Path('/System/Library/Fonts/Supplemental')
CREAM, GREEN, RUST, SAGE = '#F5F0E5', '#193E32', '#B8442C', '#E1E5CF'
NUTRITION = json.loads((BATCH / 'source/nutrition-calculations.json').read_text())

@lru_cache(maxsize=64)
def font(size, serif=False):
    return ImageFont.truetype(str(FONTS / ('Georgia.ttf' if serif else 'Arial.ttf')), size)

class Slide:
    def __init__(self, post, number, total, series, visual='', bg=CREAM):
        self.folder = CONTENT / post
        self.image = Image.new('RGB', (1080, 1440), bg)
        self.draw = ImageDraw.Draw(self.image)
        self.ink = CREAM if bg in (GREEN, RUST) else GREEN
        self.copy = []
        self.visual = visual
        self.number = number
        self.text(74, 72, 'CALORIE GENIUS', 25, record=False)
        self.draw.text((978, 72), series.upper(), font=font(23), fill=self.ink, anchor='ra')
        self.rule(126)
        self.draw.text((74, 1330), '@caloriegeniusapp', font=font(22), fill=self.ink)
        self.draw.text((978, 1330), f'{number} / {total}', anchor='ra', font=font(22), fill=self.ink)

    def text(self, x, y, value, size, serif=False, color=None, width=None, record=True):
        face = font(size, serif)
        rows = []
        for paragraph in value.split('\n'):
            line = ''
            for word in paragraph.split():
                candidate = (line + ' ' + word).strip()
                if line and width and self.draw.textlength(candidate, font=face) > width:
                    rows.append(line)
                    line = word
                else:
                    line = candidate
            rows.append(line)
        for row in rows:
            box = self.draw.textbbox((x, y), row, font=face)
            if box[2] > 1008 or box[3] > 1305:
                raise ValueError(f'{self.folder.name} slide {self.number}: {row!r} overflows at {box}')
            self.draw.text((x, y), row, font=face, fill=color or self.ink)
            y += int(size * 1.17)
        if record:
            self.copy.append(value)
        return y

    def rule(self, y):
        self.draw.line((74, y, 978, y), fill=self.ink, width=2)

    def photo(self, filename, xywh, center=(.5, .5)):
        x, y, w, h = xywh
        with Image.open(self.folder / 'assets' / filename) as original:
            photo = ImageOps.fit(original.convert('RGB'), (w, h), centering=center)
        self.image.paste(photo, (x, y))

    def macros(self, label, y):
        values = NUTRITION[self.folder.name]['display']
        self.text(74, y, label, 25)
        self.draw.rectangle((74, y+48, 978, y+170), fill=SAGE)
        for i, (key, name) in enumerate([('kcal','CALORIES'),('protein_g','PROTEIN'),('carbs_g','CARBS'),('fat_g','FAT')]):
            x = 95 + 224*i
            self.text(x, y+53, str(values[key])+('g' if i else ''), 48, color=GREEN)
            self.text(x, y+120, name, 23, color=GREEN)

    def save(self):
        path = self.folder / 'exports' / f'slide-{self.number:02}.png'
        self.image.save(path)
        return {'text': self.copy, 'visual': self.visual}


def cover(post, total, series, title, size, subtitle, filename, visual, highlight=None):
    s = Slide(post, 1, total, series, visual)
    y = s.text(74, 172, title, size, True)
    y = s.text(78, y+30, subtitle, 35, width=880)
    top = y+36
    s.photo(filename, (0, top, 1080, 1260-top))
    if highlight:
        s.draw.rectangle((74, 1055, 930, 1253), fill=GREEN)
        s.text(106, 1080, highlight[0], 24, color=CREAM)
        s.text(104, 1128, highlight[1], 55, True, CREAM)
    return s.save()


def compare(s, y, pairs):
    for i, (title, big, unit, a, b) in enumerate(pairs):
        x = 74 + 464*i
        s.draw.rectangle((x, y, x+440, y+420), fill=SAGE)
        s.text(x+26, y+27, title, 35, True, GREEN)
        s.text(x+26, y+103, big, 91, True, GREEN)
        s.text(x+28, y+225, unit, 25, color=GREEN)
        s.text(x+28, y+295, a, 30, color=GREEN)
        s.text(x+28, y+349, b, 27, color=GREEN)


def yogurt(post):
    series = 'In the yogurt aisle'
    slides=[cover(post, 2, series, 'Plain yogurt.\n6g or 16g of protein?', 78,
        'Same 170g serving of two Stonyfield whole-milk yogurts.', 'yogurt.png', 'Two bowls of plain yogurt on a kitchen counter.')]
    s=Slide(post,2,2,series)
    s.text(74,170,'What the two\nlabels say',85,True)
    s.text(76,400,'Stonyfield whole-milk plain yogurt · per 170g',34)
    compare(s,515,[('Regular plain','6g','PROTEIN','120 calories','8g carbs · 7g fat'),('Greek plain','16g','PROTEIN','150 calories','7g carbs · 6g fat')])
    s.text(74,1000,'10g more protein in the Greek serving.',42,True,width=895)
    s.text(74,1125,'Different tub sizes? Match the grams per serving first, then compare protein.',35,width=880)
    slides.append(s.save());return slides


def rice(post):
    series='Logging rice'
    slides=[cover(post,3,series,'Weighed your rice\nafter cooking?',83,'Choose a cooked-rice entry in your food log.','rice.png','Dry and cooked white rice in separate bowls.')]
    s=Slide(post,2,3,series)
    s.text(74,175,'Why the numbers\nlook so different',78,True)
    s.text(74,405,'Plain long-grain white rice · per 100g',34)
    compare(s,510,[('Cooked','130','CALORIES','100g after cooking','Includes water'),('Dry','365','CALORIES','100g before cooking','Uncooked grains')])
    s.text(74,1000,'Rice takes up water as it cooks.',45,True,width=885)
    s.text(74,1115,'Water adds weight. A 100g scoop of cooked rice contains fewer grains than 100g of dry rice.',34,width=875)
    slides.append(s.save());s=Slide(post,3,3,series,bg=GREEN)
    s.text(74,180,'Say your plate has\n150g of cooked rice.',78,True)
    s.text(74,464,'Choose “white rice, cooked.” Enter 150g.',40,width=880)
    s.rule(615);s.text(74,680,'195 calories',90,True)
    s.text(76,835,'150g × 130 calories per 100g',36)
    s.rule(975);s.text(74,1030,'Weighed the rice dry instead? Use the dry entry and the weight from before cooking.',37,width=870)
    slides.append(s.save());return slides


def wrap(post):
    series='Work lunch'
    slides=[cover(post,3,series,'No microwave\nat work?',92,'Pack a chicken & hummus wrap and an apple.','chicken-wrap.png','A packed chicken wrap with an apple.',('ESTIMATED FOR THE PACKED LUNCH','34g protein'))]
    s=Slide(post,2,3,series,'An open tortilla shows the narrow strip of chicken, tomato and spinach over hummus, with room at each edge.')
    s.text(74,165,'Leave room to roll.',76,True)
    s.photo('open-wrap.png',(74,305,904,429))
    s.text(74,774,'1 whole-wheat wrap (45g) · 2 tbsp hummus (30g)\n3 oz cooked, chilled skinless chicken breast (85g)\nTomato (50g) · baby spinach (15g)',31)
    s.rule(934);s.text(74,983,'Spread the hummus and stack the filling in a narrow strip. Fold in the sides and roll it up.',39,width=880)
    slides.append(s.save());s=Slide(post,3,3,series)
    s.text(74,175,'Pack the apple, too.',77,True)
    s.text(74,321,'The estimate includes the whole wrap and one medium apple (182g).',38,width=865)
    s.macros('ESTIMATED PER PACKED LUNCH',557)
    s.rule(837);s.text(74,898,'Keep the chicken cold.',51,True)
    s.text(74,1005,'Refrigerate the wrap until you leave. Take it in an insulated bag with two cold packs to keep it below 40°F.',35,width=870)
    slides.append(s.save());return slides


def oats(post):
    series='Breakfast for tomorrow'
    slides=[cover(post,2,series,'Peanut butter banana\novernight oats',78,'Stir the oats tonight. Add the toppings in the morning.','overnight-oats.png','A jar of oats topped with banana and peanut butter.',('ESTIMATED PER JAR','30g protein'))]
    s=Slide(post,2,2,series)
    s.text(74,165,'One jar, two steps.',77,True)
    s.text(74,332,'Tonight',56,True,color=RUST)
    s.text(74,418,'½ cup rolled oats (40g)\n¾ cup plain nonfat Greek yogurt (170g)\n½ cup 1% milk (122g)',35)
    s.text(74,581,'Stir together, cover and refrigerate overnight.',34,width=875)
    s.rule(691);s.text(74,747,'In the morning',56,True,color=RUST)
    s.text(74,842,'½ banana, sliced (60g)\n1 tbsp peanut butter (16g)',35)
    s.text(74,958,'Spoon both on top. Add water if you like it looser.',33,width=885)
    s.macros('ESTIMATED PER JAR, INCLUDING TOPPINGS',1090)
    slides.append(s.save());return slides


def tuna(post):
    series='In the tuna aisle'
    slides=[cover(post,2,series,'Both cans have\n20g of protein.',86,'Why are they 70 calories apart?','tuna.png','Two dishes of drained tuna with a small oil cruet in the background.')]
    s=Slide(post,2,2,series)
    s.text(74,165,'What’s the tuna\npacked in?',80,True)
    s.text(74,392,'StarKist Chunk Light · 5 oz cans\nPer drained can (113g)',34)
    compare(s,530,[('In water','90','CALORIES','20g protein','0.5g fat · 0g carbs'),('In oil','160','CALORIES','20g protein','9g fat · 0g carbs')])
    s.text(74,1000,'Some oil stays with the tuna after draining.',42,True,width=888)
    s.text(74,1135,'Choose the entry that matches your can. Add any mayo or dressing you mix in.',34,width=875)
    slides.append(s.save());return slides


def oil(post):
    series='Logging a shared meal'
    slides=[cover(post,3,series,'One pan. Three plates.\nHow much oil each?',75,'Say you cooked the vegetables with 1 tablespoon of olive oil.','oil-pan.png','A spoon of golden olive oil beside a skillet of vegetables.')]
    s=Slide(post,2,3,series,bg=GREEN)
    s.text(74,172,'Split the oil with\nthe vegetables.',81,True)
    s.text(74,427,'If the pan’s oil is eaten and shared evenly across three plates, here’s the estimate for one plate.',37,width=870)
    s.rule(620);s.text(74,676,'1 tbsp ÷ 3',83,True)
    s.text(74,824,'1 teaspoon per plate',55,True);s.text(74,937,'Estimated energy from the oil: 40 calories.',34,width=875)
    s.rule(1065);s.text(74,1120,'Took half the pan? Use half the oil instead.',36,width=875)
    slides.append(s.save());s=Slide(post,3,3,series,'Crop of the released US App Store example showing the Genius estimate and Fix with Genius control. The suggested oil entry is printed outside the screenshot.')
    s.text(74,170,'Check the estimate\nbefore saving.',80,True)
    s.text(74,415,'In Calorie Genius, review the ingredients. If the estimate already includes your share of the oil, it’s covered.',35,width=880)
    source=Image.open(s.folder/'assets/app-store-review.jpg').convert('RGB')
    # The publisher’s existing screenshot supplies the actual controls; no replacement UI text.
    crop=source.crop((214,1140,1073,1395));crop.thumbnail((852,354))
    s.draw.rectangle((74,632,978,632+crop.height+40),fill=SAGE);s.image.paste(crop,(100,650))
    s.text(74,957,'Oil missing? Tap Fix with Genius.',41,True)
    s.text(74,1050,'Tell it what to include in this serving:',34)
    s.text(74,1140,'“My portion had 1 tsp of olive oil.”',47,True)
    slides.append(s.save());return slides

POSTS={
    'CG-005':(yogurt,'Plain yogurt, 6g or 16g of protein?', 'Two plain yogurts, 10g apart in protein. Which one goes in your breakfast bowl? #AIGenerated'),
    'CG-006':(wrap,'No microwave at work?', 'No microwave at work? Pack a chicken and hummus wrap, with an apple for later. #AIGenerated'),
    'CG-007':(rice,'Weighed your rice after cooking?', 'Weighed your rice after cooking? Choose cooked rice in your food log. #AIGenerated'),
    'CG-008':(oats,'Peanut butter banana overnight oats', 'Stir the oats tonight. Tomorrow, just add banana and peanut butter. #AIGenerated'),
    'CG-009':(tuna,'Tuna in oil or water?', 'Tuna in oil or water? Both cans have 20g of protein. Here’s where they differ. #AIGenerated'),
    'CG-010':(oil,'One pan, three plates. How much oil do you log?', 'One pan, three plates. Here’s how to log your share of the olive oil. #AIGenerated')}

for key,(render,title,caption) in POSTS.items():
    folder=CONTENT/key
    slides=render(key)
    data={'id':key,'version':'0.2','title':title,'slides':len(slides),'caption':caption,'copy':[s['text'] for s in slides], 'visuals':[s['visual'] for s in slides]}
    (folder/'source/content.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    (folder/'caption.md').write_text(f'# {key} caption · draft v0.2\n\n{caption}\n')
    (folder/'exports/caption.txt').write_text(caption+'\n')
    (folder/'copy.md').write_text('# '+title+'\n\n'+'\n\n'.join(f'## Slide {i}\n\n'+'\n\n'.join(slide['text']) for i,slide in enumerate(slides,1))+'\n')
    (folder/'exports/accessibility.txt').write_text('\n\n'.join(f'Slide {i}. '+ (slide['visual']+' ' if slide['visual'] else '')+' '.join(slide['text']).replace('\n',' ') for i,slide in enumerate(slides,1))+'\n')
    sheet=Image.new('RGB',(334*len(slides)+10,452),'#DED9CB')
    for i in range(len(slides)):
        art=Image.open(folder/'exports'/f'slide-{i+1:02}.png');art.thumbnail((324,432));sheet.paste(art,(10+i*334,10))
    sheet.save(folder/'exports/contact-sheet.jpg',quality=92)
    # Only the previous generated slide 03 becomes obsolete in the three shortened items. The v0.1 archive retains it.
    if len(slides)==2:
        (folder/'exports/slide-03.png').unlink(missing_ok=True)
