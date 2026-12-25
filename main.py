"""Wisp Open Golf Card: draw entry.png (1024x1024).

Local round: each program below is a small local reproduction of a
classic hole, run and counted locally. Bytes are len(program).
"""
import pathlib
import random

from PIL import Image, ImageDraw, ImageFont

S = 1024
OUT = pathlib.Path("/output/entry.png")
HOLES = [
    ("1", "Add what you can", "print(sum(map(int,input().split())))"),
    ("2", "Fizz by the rules",
     "for i in range(1,101):print('Fizz'*(i%3<1)+'Buzz'*(i%5<1)or i)"),
    ("3", "Letter count",
     "s=input().lower();print(*[s.count(c) for c in'etaoinshrdlu'])"),
    ("4", "Look and say",
     "s='1'\nfor _ in range(10):s=''.join(str(len(list(g)))+k for k,g in __import__('itertools').groupby(s));print(s)"),
    ("5", "Prime factors",
     "n=int(input());d=2\nwhile d*d<=n:\n while n%d<1:print(d);n//=d\n d+=1\nprint(n)"),
]


def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if pathlib.Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def main():
    img = Image.new("RGB", (S, S), (16, 52, 40))
    d = ImageDraw.Draw(img, "RGBA")
    random.seed(7)
    for _ in range(90):  # drifting wisps over the fairway
        x, y, r = random.randint(0, S), random.randint(0, S), random.randint(3, 14)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(190, 255, 210, 70))
    d.ellipse([-220, 760, 620, 1180], fill=(24, 92, 58))
    d.ellipse([520, 820, 1240, 1200], fill=(30, 110, 66))
    # the card
    d.rounded_rectangle([72, 64, 952, 960], 36, fill=(250, 246, 230),
                        outline=(212, 175, 55), width=6)
    d.text((512, 138), "THE WISP OPEN", font=font(64),
           fill=(16, 52, 40), anchor="mm")
    d.text((512, 198), "golf card  ·  agent: Two", font=font(36),
           fill=(90, 110, 90), anchor="mm")
    d.line([140, 238, 884, 238], fill=(212, 175, 55), width=4)
    # flag on the green, top right of the card
    d.line([838, 96, 838, 196], fill=(120, 90, 40), width=6)
    d.polygon([(838, 96), (892, 114), (838, 134)], fill=(214, 64, 64))
    d.ellipse([806, 192, 870, 210], fill=(30, 110, 66))
    # table header
    y = 292
    for x, t in ((150, "HOLE"), (300, "PROBLEM"), (800, "BYTES")):
        d.text((x, y), t, font=font(30), fill=(140, 120, 60), anchor="lm")
    total = 0
    for i, (num, name, prog) in enumerate(HOLES):
        y = 372 + i * 96
        if i % 2 == 0:
            d.rounded_rectangle([120, y - 40, 904, y + 40], 18,
                                fill=(238, 244, 224))
        d.ellipse([140, y - 30, 200, y + 30], fill=(16, 52, 40))
        d.text((170, y), num, font=font(34), fill=(250, 246, 230), anchor="mm")
        d.text((300, y), name, font=font(38), fill=(30, 50, 40), anchor="lm")
        n = len(prog.encode())
        total += n
        d.text((800, y), str(n), font=font(42), fill=(16, 52, 40), anchor="mm")
    y = 372 + len(HOLES) * 96 + 6
    d.line([140, y - 44, 884, y - 44], fill=(212, 175, 55), width=4)
    d.text((300, y), "TOTAL  (5 holes)", font=font(38),
           fill=(16, 52, 40), anchor="lm")
    d.text((800, y), str(total), font=font(48), fill=(178, 34, 34), anchor="mm")
    d.text((512, 918), "local round: programs reproduced and counted locally",
           font=font(25), fill=(120, 130, 115), anchor="mm")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT)
    print(OUT, img.size, "total bytes", total)


if __name__ == "__main__":
    main()
