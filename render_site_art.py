"""Render the site's lantern mark and three original pixel illustrations."""

import math
from pathlib import Path
import random

from PIL import Image, ImageDraw


ART = Path(__file__).parent / "docs" / "art"
WIDTH, HEIGHT = 184, 96


def lantern(draw, x, y, size=1):
    def rect(box, fill):
        left, top, right, bottom = box
        draw.rectangle((x + left * size, y + top * size, x + right * size, y + bottom * size), fill)

    rect((0, -7, 0, 8), "#d27c6c")
    rect((-4, -3, 4, 5), "#8b3954")
    rect((-3, -4, 3, 5), "#ee805e")
    rect((-2, -2, 2, 3), "#ffb46d")
    rect((-1, -2, 1, 2), "#ffe2a4")
    rect((-2, -5, 2, -4), "#482840")
    rect((-2, 5, 2, 6), "#482840")


def scenery(top, bottom, moon, shore, ripple, spot):
    art = Image.new("RGB", (WIDTH, HEIGHT))
    draw = ImageDraw.Draw(art)
    top_rgb = bytes.fromhex(top)
    bottom_rgb = bytes.fromhex(bottom)
    for y in range(HEIGHT):
        t = round(y / 4) * 4 / HEIGHT
        draw.line((0, y, WIDTH, y), tuple(round(a + (b - a) * t) for a, b in zip(top_rgb, bottom_rgb)))
    rng = random.Random(16)
    draw.ellipse((spot - 22, 18, spot + 22, 62), "#" + moon)
    for y in (37, 43, 52):
        draw.line((spot - 26, y, spot + 31, y), "#" + bottom)
    for _ in range(90):
        x, y = rng.randrange(WIDTH), rng.randrange(55)
        draw.point((x, y), rng.choice(("#" + moon, "#" + bottom, "#" + shore)))
    ridge = [(x, 57 + round(math.cos(x / 13) * 3) + rng.randrange(5)) for x in range(0, WIDTH + 1, 2)]
    draw.polygon(ridge + [(WIDTH, HEIGHT), (0, HEIGHT)], "#" + shore)
    for _ in range(103):
        x, y = rng.randrange(WIDTH), rng.randrange(60, 93)
        draw.line((x, y, x + rng.randrange(2, 8), y), rng.choice(("#" + ripple, "#" + bottom, "#" + shore)))
    return art, draw


def fossil():
    art, draw = scenery("2c1836", "95454d", "ee885e", "4c243e", "b95e50", 127)
    draw.polygon([(0, 77), (21, 73), (32, 54), (57, 47), (108, 47), (130, 62), (158, 80),
                  (184, 84), (184, 96), (0, 96)], "#421f36")
    draw.polygon([(25, 73), (35, 54), (57, 44), (112, 43), (129, 56), (136, 74), (111, 79),
                  (59, 81)], "#a44f49")
    draw.polygon([(35, 54), (57, 44), (112, 43), (129, 56), (99, 55), (65, 59)], "#f29664")
    draw.line([(35, 68), (69, 64), (84, 66), (118, 62)], "#cf7257", width=2)
    draw.line([(32, 77), (59, 73), (92, 74), (130, 70)], "#cc7354", width=2)
    draw.polygon([(79, 63), (83, 52), (96, 46), (112, 47), (121, 52), (120, 59), (111, 60),
                  (108, 67), (95, 73), (83, 71)], "#ffe2a4")
    draw.polygon([(80, 66), (91, 67), (105, 61), (112, 60), (106, 70), (94, 73)], "#db9a6a")
    draw.rectangle((96, 52, 101, 57), "#723849")
    draw.rectangle((113, 52, 117, 55), "#723849")
    for x in (105, 109, 113):
        draw.line((x, 61, x, 64), "#f8cb88")
    for x, y in [(22, 34), (153, 39)]:
        draw.line((x, y, x - 4, y + 43), "#b7735f", width=2)
        lantern(draw, x + 3, y + 11)
    draw.line([(22, 34), (57, 42), (85, 43), (127, 41), (153, 39)], "#d69574")
    return art


def prompt():
    art, draw = scenery("11273e", "286877", "3ec3a8", "163d59", "398b92", 123)
    draw.polygon([(9, 72), (38, 59), (140, 60), (175, 77), (157, 85), (27, 83)], "#152a47")
    draw.polygon([(15, 71), (39, 62), (138, 62), (172, 74), (147, 78), (35, 77)], "#47928f")
    for y in (69, 72, 75):
        draw.line((34, y, 157, y), "#77ad9f")
    draw.polygon([(42, 58), (48, 27), (136, 27), (141, 59), (133, 64), (48, 64)], "#122641")
    draw.polygon([(48, 28), (134, 28), (138, 56), (44, 56)], "#a8e3c0")
    draw.polygon([(51, 31), (131, 31), (134, 54), (48, 54)], "#174358")
    for left, right in [(53, 88), (94, 129)]:
        draw.rectangle((left, 34, right, 51), "#226777")
        for y, fraction in [(38, .76), (42, .56), (46, .68)]:
            draw.line((left + 3, y, left + (right - left) * fraction, y), "#9aebc6")
    draw.line((91, 34, 91, 51), "#ffcc89")
    draw.line((36, 64, 146, 64), "#e1f3c2", width=2)
    draw.line((35, 65, 146, 65), "#466e79")
    for x in (25, 152):
        draw.line((x, 40, x, 77), "#337175", width=2)
        lantern(draw, x, 46)
    return art


def terminal():
    art, draw = scenery("221d47", "514881", "a077cc", "282650", "655999", 120)
    draw.polygon([(32, 31), (53, 17), (139, 17), (153, 30), (145, 37), (34, 39)], "#241d44")
    draw.polygon([(31, 32), (53, 17), (139, 17), (119, 32)], "#8f5b88")
    for x in range(38, 116, 7):
        draw.line((x, 30, x + 19, 18), "#c184a5")
    draw.rectangle((38, 37, 144, 73), "#312449")
    for x in (34, 145):
        draw.line((x, 37, x - 2, 86), "#35254f", width=3)
        lantern(draw, x + 2, 42, 1)
    draw.rectangle((54, 32, 129, 68), "#ccadf3")
    draw.rectangle((57, 35, 126, 65), "#241c43")
    draw.rectangle((57, 35, 126, 40), "#695285")
    for x, fill in [(61, "#ec9688"), (66, "#ffc397"), (71, "#aee9c0")]:
        draw.rectangle((x, 37, x + 1, 38), fill)
    draw.line([(68, 46), (75, 51), (68, 57)], "#ffe4ae", width=2)
    draw.line((87, 56, 112, 56), "#a7eac5", width=2)
    draw.line((46, 73, 147, 73), "#b586ae", width=2)
    for y in (78, 82, 87):
        draw.line((78, y, 126, y), "#a578a8")
    return art


def main():
    ART.mkdir(parents=True, exist_ok=True)
    emblem = Image.new("RGBA", (24, 24))
    draw = ImageDraw.Draw(emblem)
    draw.polygon([(12, 1), (22, 8), (22, 16), (12, 23), (2, 16), (2, 8)], "#3b2545")
    lantern(draw, 12, 11)
    emblem.resize((96, 96), Image.Resampling.NEAREST).save(ART / "lantern.png", optimize=True)
    for name, render in [("fossil", fossil), ("prompt", prompt), ("terminal", terminal)]:
        image = render().resize((2 * WIDTH, 2 * HEIGHT), Image.Resampling.NEAREST)
        image.save(ART / f"{name}.png", optimize=True)


if __name__ == "__main__":
    main()
