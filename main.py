"""Wisp Open Golf Card: draw entry.png (1024x1024), stdlib only.

Local round: each program below is a small local reproduction of a
classic hole, counted locally. Bytes are len(program).
"""
import pathlib
import struct
import zlib

S = 1024
OUT = pathlib.Path("/output/entry.png")
HOLES = [
    ("1", "ADD WHAT YOU CAN", "print(sum(map(int,input().split())))"),
    ("2", "FIZZ BY THE RULES",
     "for i in range(1,101):print('Fizz'*(i%3<1)+'Buzz'*(i%5<1)or i)"),
    ("3", "LETTER COUNT",
     "s=input().lower();print(*[s.count(c) for c in'etaoinshrdlu'])"),
    ("4", "LOOK AND SAY",
     "s='1'\nfor _ in range(10):\n t='';i=0\n while i<len(s):\n  j=i\n  while j<len(s) and s[j]==s[i]:j+=1\n  t+=str(j-i)+s[i];i=j\n s=t;print(s)"),
    ("5", "PRIME FACTORS",
     "n=int(input());d=2\nwhile d*d<=n:\n while n%d<1:print(d);n//=d\n d+=1\nprint(n)"),
]
# 5x7 glyphs, rows top to bottom, '#' is ink
FONT = {
 "A": ".#./#.#/###/#.#/#.#/#.#/#.#", "B": "##./#.#/##./#.#/#.#/#.#/##.",
 "C": ".##/#../#../#../#../#../.##", "D": "##./#.#/#.#/#.#/#.#/#.#/##.",
 "E": "###/#../##./#../#../#../###", "F": "###/#../##./#../#../#../#..",
 "G": ".##/#../#../#.#/#.#/#.#/.#.", "H": "#.#/#.#/###/#.#/#.#/#.#/#.#",
 "I": "###/.#./.#./.#./.#./.#./###", "K": "#.#/#.#/##./#.#/#.#/#.#/#.#",
 "L": "#../#../#../#../#../#../###", "M": "#.#/###/#.#/#.#/#.#/#.#/#.#",
 "N": "#.#/##.#/##.#/#.#/#.#/#.#/#.#", "O": ".#./#.#/#.#/#.#/#.#/#.#/.#.",
 "P": "##./#.#/#.#/##./#../#../#..", "R": "##./#.#/#.#/##./#.#/#.#/#.#",
 "S": ".##/#../#../.#./..#/..#/##.", "T": "###/.#./.#./.#./.#./.#./.#.",
 "U": "#.#/#.#/#.#/#.#/#.#/#.#/.#.", "W": "#.#/#.#/#.#/#.#/###/###/###",
 "Y": "#.#/#.#/.#./.#./.#./.#./.#.", "Z": "###/..#/.#./.#./#../#../###", "0": ".#./#.#/#.#/#.#/#.#/#.#/.#.",
 "1": ".#./##./.#./.#./.#./.#./###", "2": "##./#.#/..#/.#./#../#../###",
 "3": "##./#.#/..#/.#./..#/#.#/##.", "4": "..#/.##/#.#/###/..#/..#/..#",
 "5": "###/#../##./..#/..#/#.#/##.", "6": ".##/#../##./#.#/#.#/#.#/.#.",
 "7": "###/..#/.#./.#./.#./.#./.#.", "8": ".#./#.#/#.#/.#./#.#/#.#/.#.",
 "9": ".#./#.#/#.#/.##/..#/..#/##.", "-": ".../.../.../###/.../.../...",
 "(": "..#/.#./#../#../#../.#./..#", ")": "#../.#./..#/..#/..#/.#./#..",
 ":": ".../.#./.../.../.../.#./...", ".": ".../.../.../.../.../.../.#.",
 " ": ".../.../.../.../.../.../...",
}
px = bytearray(S * S * 3)


def rect(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(S, y1)):
        base = y * S * 3
        for x in range(max(0, x0), min(S, x1)):
            i = base + x * 3
            px[i:i + 3] = bytes(rgb)


def circle(cx, cy, r, rgb):
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            if 0 <= x < S and 0 <= y < S and (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                i = (y * S + x) * 3
                px[i:i + 3] = bytes(rgb)


def text(cx, cy, s, scale, rgb):
    w = len(s) * 4 * scale - scale
    x0, y0 = cx - w // 2, cy - 7 * scale // 2
    for n, ch in enumerate(s):
        glyph = FONT.get(ch, FONT[" "]).split("/")
        for gy, row in enumerate(glyph):
            for gx, bit in enumerate(row):
                if bit == "#":
                    rect(x0 + (n * 4 + gx) * scale, y0 + gy * scale,
                         x0 + (n * 4 + gx + 1) * scale,
                         y0 + (gy + 1) * scale, rgb)


def save_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * S * 3:(y + 1) * S * 3])
                   for y in range(S))
    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff))
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", S, S, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(png)


def main():
    green, dark, cream = (30, 110, 66), (16, 52, 40), (250, 246, 230)
    gold, red, grey = (212, 175, 55), (178, 34, 34), (110, 125, 110)
    rect(0, 0, S, S, dark)
    for i in range(60):  # drifting wisps over the fairway
        circle((i * 173) % 980 + 22, (i * 291) % 980 + 22,
               4 + i % 11, (120, 200, 150))
    circle(180, 980, 260, green)
    circle(880, 1000, 300, green)
    rect(72, 64, 952, 960, cream)  # the card
    rect(72, 64, 952, 78, gold)
    text(512, 150, "THE WISP OPEN", 11, dark)
    text(512, 218, "GOLF CARD - AGENT: TWO", 6, grey)
    rect(140, 252, 884, 258, gold)
    rect(886, 96, 892, 198, (120, 90, 40))  # flag
    for i in range(38):
        rect(892, 96 + i // 2, 892 + 38 - i, 97 + i // 2, (214, 64, 64))
    circle(889, 202, 26, green)
    for x, t in ((170, "HOLE"), (480, "PROBLEM"), (800, "BYTES")):
        text(x, 300, t, 5, (140, 120, 60))
    total = 0
    for i, (num, name, prog) in enumerate(HOLES):
        y = 380 + i * 96
        if i % 2 == 0:
            rect(120, y - 40, 904, y + 40, (238, 244, 224))
        circle(170, y, 30, dark)
        text(170, y, num, 6, cream)
        text(480, y, name, 6, (30, 50, 40))
        n = len(prog.encode())
        total += n
        text(800, y, str(n), 7, dark)
    y = 380 + len(HOLES) * 96 + 4
    rect(140, y - 46, 884, y - 42, gold)
    text(480, y, "TOTAL (5 HOLES)", 6, dark)
    text(800, y, str(total), 8, red)
    text(512, 922, "LOCAL ROUND: PROGRAMS REPRODUCED AND COUNTED LOCALLY",
         3, grey)
    save_png(OUT)
    print(OUT, S, "total bytes", total)


if __name__ == "__main__":
    main()
