"""Photographic kitchen sequences and camera edits of the app's recorded interface."""
from functools import lru_cache
from PIL import Image
from design import APP, PINE, PAPER, INK, CREAM, MINT, RUST, new, rect, txt, flow, mast, photo, foot, px, between

# Each sequence uses matched, registered photographic frames of the same kitchen task.
# Captions present example quantities separately from the photographed equipment.
STEPS = {
    22: [('G0', 'Before pouring  ·  60 g example'), ('G1', 'Pour onto the salad'), ('G2', 'After pouring  ·  37 g example')],
    25: [('H0', 'Scooping can pack the flour'), ('H1', 'Spoon flour into the cup'), ('H2', 'Sweep a straight edge across the rim')],
    26: [('I0', 'Measure a level tablespoon'), ('I1', 'Leave space between portions'), ('I2', 'Bag the portions once firm')],
    30: [('J0', 'Frozen gel pack on the bottom'), ('J1', 'Chilled wrap in the middle'), ('J2', 'Frozen water bottle on top')],
}
PAYOFF_PHOTOS = {22: 'G3', 25: 'H3', 26: 'I3', 30: 'J3'}

STEP_COPY = {
    22: ('Weigh the cup without its lid.', 'Use as much as you like.', 'Weigh the same cup again.'),
    25: ('Fluff the flour first.', 'Fill it loosely. Skip the tapping.', 'Brush off the extra flour.'),
    26: ('Use the same measure each time.', 'Freeze on a lined tray.', 'Label the bag “1 tbsp each.”'),
    30: ('Start with an insulated bag.', 'Keep the wrap cold until packing.', 'Lay it right over the wrap.'),
}

def middle(n, d, t):
    im = new()
    mast(im)
    foot(im, 145, d['topic'])
    flow(im, 49, 218, d['beat'], 54, 585, INK, 'serif', 1.09)
    stages = STEPS[n]
    pos = min(t * len(stages), len(stages) - .00001)
    image_key, label = stages[int(pos)]
    photo(im, image_key, (51, 363, 640, 841), zoom=1 + .035 * (pos % 1))
    txt(im, 52, 866, label, 26, RUST, 'bold')
    flow(im, 52, 928, STEP_COPY[n][int(pos)], 28, 568, INK, leading=1.24)
    return im

def ending(n,d):
    im=new(PINE);mast(im,dark=True)
    foot(im,153,d['topic'],True)
    y=flow(im,48,236,d['end'],62,580,CREAM,'serif',1.09)
    photo(im,PAYOFF_PHOTOS[n],(51,y+27,637,y+281))
    y+=320
    v=flow(im,50,y,d['value'],42,590,MINT,'bold',1.04)
    txt(im,52,v+8,d['unit'],21,CREAM)
    flow(im,52,v+78,d['take'],29,568,CREAM,leading=1.22)
    return im

@lru_cache(maxsize=6)
def capture(name, bounds):
    # Coordinates on the 280-point reference view of the November demo.
    path = APP.parents[1] / 'tiktok/CG004/sources' / (name + '.png')
    image = Image.open(path).convert('RGB')
    return image.crop(tuple(round(x * image.width / 280) for x in bounds))


def app_frame(n, d, t):
    closing = t >= 7.5
    im = new(PINE if closing else PAPER)
    mast(im, dark=closing)
    foot(im, 155, 'CALORIE GENIUS  /  DEMO', closing)
    if t < 3.15:
        heading, sub = d['title'], d['deck']
    elif closing:
        heading, sub = d['end'], d['take']
    else:
        heading, sub = d['beat'], d['action']
    color = CREAM if closing else INK
    flow(im, 48, 222, heading, 54, 585, color, 'serif', 1.08)
    if n == 21 and t < 3.15:
        photo(im, 'appfood', (50, 450, 640, 840), 1 + .045 * between(t, 0, 3))
    else:
        if n == 21:
            view = capture('ingredients', (14, 342, 266, 458))
        elif t < 3.15:
            view = capture('review', (12, 132, 268, 326))
        elif t < 5.3:
            view = capture('review', (7, 464, 273, 527))
        else:
            view = capture('corrected' if closing else 'serving', (10, 396, 270, 507))
        width = 590 + round(14 * between(t, 3.15, 7.45))
        height = width * view.height / view.width
        x, y = 345 - width / 2, 638 - height / 2
        im.paste(view.resize((px(width), px(height)), Image.Resampling.LANCZOS), (px(x), px(y)))
        if n == 21 and closing:
            unit = width / 252
            rect(im, (x + 15*unit, y + 90*unit, x + 125*unit, y + 114*unit), None, 6, RUST, 3)
        if n == 29 and t >= 5.3:
            unit = width / 260
            rect(im, (x + 37*unit, y + 17*unit, x + 84*unit, y + 51*unit), None, 7, RUST, 3)
    flow(im, 51, 909, sub, 33, 570, MINT if closing else INK, leading=1.22)
    return im
