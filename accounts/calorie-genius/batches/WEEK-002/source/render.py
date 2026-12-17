"""Rebuild the two-slide TikTok posts from posts.json and the tracked stock photos."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

BATCH = Path(__file__).resolve().parents[1]
CONTENT = BATCH.parents[1] / "content"
FONTS = Path("/System/Library/Fonts/Supplemental")
GREEN, CREAM, SAGE, RUST = "#193e32", "#f7f2e7", "#e0e8d5", "#9d3e2e"
LEFT, RIGHT = 76, 990


def face(size, style="sans"):
    name = {"sans": "Arial.ttf", "serif": "Georgia.ttf", "bold": "Arial Bold.ttf"}[style]
    return ImageFont.truetype(str(FONTS / name), size)


def fit(draw, lines, width, size, style):
    while max(draw.textlength(line, font=face(size, style)) for line in lines) > width:
        size -= 1
    return size


def paragraph(draw, text, x, y, width, size=48, ink=GREEN, style="sans"):
    font = face(size, style)
    for block in text.splitlines():
        line = ""
        for word in block.split():
            trial = (line + " " + word).strip()
            if line and draw.textlength(trial, font=font) > width:
                draw.text((x, y), line, font=font, anchor="lt", fill=ink)
                y += round(size * 1.26)
                line = word
            else:
                line = trial
        draw.text((x, y), line, font=font, anchor="lt", fill=ink)
        y += round(size * 1.26)
    return y


def furniture(draw, post, page, ink):
    draw.text((LEFT, 72), "CALORIE GENIUS", font=face(27, "bold"), anchor="lt", fill=ink)
    draw.text((RIGHT, 72), post["tag"].upper(), font=face(25), anchor="rt", fill=ink)
    draw.line((LEFT, 121, RIGHT, 121), fill=ink, width=2)
    draw.text((RIGHT, 1330), f"{page} / 2", font=face(24), anchor="rt", fill=ink)


def build(post):
    folder = CONTENT / post["id"]
    exports = folder / "exports"
    photo = post["photo"]
    cover = Image.new("RGB", (1080, 1440), CREAM)
    d = ImageDraw.Draw(cover)
    furniture(d, post, 1, GREEN)
    size = fit(d, post["head"], RIGHT - LEFT, 90, "serif")
    for i, line in enumerate(post["head"]):
        d.text((LEFT, 173 + i * (size + 8)), line, font=face(size, "serif"), fill=GREEN, anchor="lt")
    end = paragraph(d, post["tease"], LEFT, 500, RIGHT-LEFT, 38)
    assert end < 611, post["id"]
    with Image.open(folder / "assets/cover.jpg") as original:
        cropped = ImageOps.fit(ImageOps.exif_transpose(original).convert("RGB"), (1080, 652))
    cover.paste(cropped, (0, 632))
    d.text((LEFT, 1330), photo["photographer"] + " / Unsplash", font=face(23), anchor="lt", fill=GREEN)
    cover.save(exports / "slide-01.jpg", quality=94, subsampling=0)

    answer = Image.new("RGB", (1080, 1440), GREEN)
    d = ImageDraw.Draw(answer)
    furniture(d, post, 2, CREAM)
    labelsize = fit(d, [post["label"]], RIGHT-LEFT, 29, "bold")
    d.text((LEFT, 220), post["label"], font=face(labelsize, "bold"), fill=SAGE, anchor="lt")
    size = fit(d, [post["hero"]], RIGHT-LEFT, 125, "serif")
    d.text((LEFT, 297), post["hero"], font=face(size, "serif"), fill=CREAM, anchor="lt")
    end = paragraph(d, post["detail"], LEFT, 525, RIGHT-LEFT, 52, CREAM)
    assert end < 950, (post["id"], end)
    d.rectangle((0, 956, 1080, 1278), fill=SAGE)
    end = paragraph(d, post["take"], LEFT, 1008, RIGHT-LEFT, 43)
    assert end < 1262, (post["id"], end)
    size = fit(d, [post["source"]], 815, 24, "sans")
    d.text((LEFT, 1330), post["source"], font=face(size), anchor="lt", fill=CREAM)
    answer.save(exports / "slide-02.jpg", quality=94, subsampling=0)


if __name__ == "__main__":
    for item in json.loads((BATCH / "source/posts.json").read_text()):
        build(item)
