"""An original 16-bit banner of a riverside coding setup. Requires Pillow."""

import math
from pathlib import Path
import random

from PIL import Image, ImageDraw, ImageFont

from render_site_art import lantern


WIDTH, HEIGHT = 320, 108
FRAMES = 72
ASSETS = Path(__file__).parent / "assets"
FONTS = Path(r"C:\Windows\Fonts")


def gradient(draw, top, bottom, stops):
    for y in range(top, bottom):
        position = (y - top) / (bottom - top - 1)
        for (start, first), (end, last) in zip(stops, stops[1:]):
            if position <= end:
                weight = (position - start) / (end - start)
                color = tuple(round(a + weight * (b - a)) for a, b in zip(bytes.fromhex(first), bytes.fromhex(last)))
                draw.line((0, y, WIDTH - 1, y), fill=color)
                break


def palm(draw, x, y, size, phase, dark, light):
    top_x, top_y = x + size * .18, y - size
    draw.line([(x, y), (x + size * .06, y - size * .55), (top_x, top_y)], dark, width=max(1, size // 8))
    draw.line([(x + 1, y), (x + size * .08, y - size * .53), (top_x + 1, top_y)], light)
    for angle, length in [(-2.66, .62), (-2.12, .46), (-1.45, .46), (-.72, .54), (-.07, .62), (.5, .53)]:
        angle += .035 * math.sin(phase)
        points = []
        for i in range(9):
            t = i / 8
            points.append((top_x + math.cos(angle) * size * length * t,
                           top_y + math.sin(angle) * size * length * t - size * .21 * t * (1 - t)))
        draw.line(points, light, width=1)
        for i, (px, py) in enumerate(points[1:-1], 1):
            droop = size * .14 * math.sin(math.pi * i / 8)
            draw.polygon([(px - 1, py), (px + 1, py - 1), (px + math.cos(angle) * droop * .72, py + droop)], fill=dark)
    draw.rectangle((top_x - 1, top_y, top_x + 2, top_y + 2), fill="#97745b")


def skyline(art):
    draw = ImageDraw.Draw(art)
    gradient(draw, 0, 65, [(0, "141631"), (.48, "472753"), (.77, "a74966"), (1, "f18d68")])
    rng = random.Random(61)
    for _ in range(110):
        x, y = rng.randrange(WIDTH), rng.randrange(3, 52)
        if x < 212 or x > 258 or y < 18:
            draw.point((x, y), fill=rng.choice(("#62486e", "#8f6387", "#d69b91")))
    for x, y in [(31, 17), (85, 15), (186, 11), (218, 18), (278, 14)]:
        draw.line((x - 2, y, x + 2, y), fill="#f7bc9a")
        draw.line((x, y - 1, x, y + 1), fill="#ffe4ac")
    for radius, color in [(23, "#af516b"), (20, "#d16b6b"), (17, "#fd9569"), (14, "#ffd58b")]:
        draw.ellipse((232 - radius, 34 - radius, 232 + radius, 34 + radius), fill=color)
    for x, y, width in [(20, 27, 62), (72, 42, 51), (177, 31, 45), (209, 40, 55), (262, 25, 50)]:
        draw.polygon([(x, y + 3), (x + width * .2, y + 2), (x + width * .31, y), (x + width * .56, y),
                      (x + width * .7, y + 1), (x + width * .83, y + 1), (x + width, y + 3)], fill="#82425f")
        draw.line((x + width * .15, y + 4, x + width * .86, y + 4), fill="#be6472")
    for baseline, offset, ink in [(58, 0, "#a56071"), (62, 17, "#655168"), (64, 33, "#39465c")]:
        ridge = [(x, baseline - rng.randrange(3) - round(2 * math.sin((x + offset) / 15)))
                 for x in range(0, WIDTH + 2, 2)]
        draw.polygon(ridge + [(WIDTH, 65), (0, 65)], fill=ink)
    for x in (63, 73, 89, 203, 218, 246):
        draw.rectangle((x, 59, x + 2, 60), fill="#e6a576")


def render_water(draw, phase):
    gradient(draw, 65, HEIGHT, [(0, "286274"), (.49, "1b445f"), (1, "131e37")])
    rng = random.Random(364)
    for y in range(65, HEIGHT):
        depth = (y - 65) / 43
        for _ in range(rng.randrange(8, 19)):
            x = rng.randrange(WIDTH) + math.sin(phase + y * .37) * 3
            width = rng.randrange(2, 9) + 7 * depth
            color = rng.choice(("#3f7a83", "#2c677a", "#2f526e", "#467984"))
            draw.line((x, y, x + width, y), fill=color)
        for _ in range(4):
            x = 230 + rng.randrange(-14, 15) + 6 * math.sin(phase + y * .31)
            draw.line((x, y, x + rng.randrange(1, 7), y), fill=rng.choice(("#d39d81", "#a77d83", "#e7aa80")))


def dock(draw, phase):
    draw.polygon([(247, 64), (272, 59), (288, 62), (320, 56), (320, 69), (285, 68)], fill="#1a394b")
    for x, y, height in [(307, 65, 33), (294, 64, 24), (252, 62, 19), (30, 67, 30), (15, 68, 37)]:
        palm(draw, x, y, height, phase + x, "#173849", "#376a65")
    for post in (259, 277, 289, 302):
        draw.line((post, 58, post - 2, 72), fill="#132939", width=2)
    draw.rectangle((260, 46, 290, 61), fill="#423846")
    draw.polygon([(251, 48), (262, 37), (285, 37), (297, 48)], fill="#643f50")
    for x in range(253, 283, 5):
        draw.line((x, 47, x + 12, 38), fill="#9a665c")
    draw.line((252, 48, 297, 48), fill="#c28c6b")
    for x in (265, 278):
        draw.rectangle((x, 51, x + 6, 57), fill="#ac634e")
        draw.rectangle((x + 1, 52, x + 5, 56), fill="#ffbd78")
        draw.line((x + 3, 52, x + 3, 56), fill="#aa6857")
    draw.line((255, 62, 313, 62), fill="#ba896a", width=2)
    lantern(draw, 297, 53)
    draw.polygon([(0, 61), (28, 63), (45, 62), (67, 68), (54, 72), (0, 75)], fill="#1a3948")
    draw.line((10, 67, 51, 67), fill="#c68c65", width=2)
    for x in (18, 34, 49):
        draw.line((x, 64, x, 75), fill="#322936", width=2)
    lantern(draw, 7, 61)


def workstation(draw, phase):
    bob = round(math.sin(phase) * 1.3)

    def polygon(points, fill):
        draw.polygon([(x, y + bob) for x, y in points], fill=fill)

    def line(points, fill, width=1):
        draw.line([(x, y + bob) for x, y in points], fill=fill, width=width)

    for i in range(4):
        y = 88 + i * 3
        shift = round(4 * math.sin(phase + i))
        line([(64 - i * 5 + shift, y), (210 + i * 4 + shift, y)], ("#4a8a8a", "#5c9e98", "#376d7a", "#2f5f71")[i])
    polygon([(66, 75), (90, 78), (192, 77), (222, 72), (210, 85), (187, 93), (101, 93), (80, 86)], "#201f33")
    polygon([(72, 76), (92, 79), (193, 78), (218, 73), (201, 85), (181, 91), (102, 90), (82, 85)], "#9a514b")
    polygon([(86, 80), (193, 78), (209, 77), (188, 84), (101, 85)], "#c07c58")
    line([(70, 76), (90, 79), (194, 78), (217, 73)], "#ffd08b", 2)
    line([(99, 87), (181, 88), (196, 84)], "#d18b64")
    line([(106, 91), (183, 91), (201, 86)], "#784353")
    # A conical hat rests on the boat beside the laptop.
    polygon([(102, 69), (86, 78), (116, 79)], "#734a4b")
    polygon([(102, 69), (88, 77), (115, 77)], "#ffca79")
    line([(102, 70), (106, 76), (113, 77)], "#c58a60")
    # The workstation is drawn large enough for the terminal prompt to read at profile width.
    polygon([(119, 38), (179, 38), (183, 41), (184, 72), (179, 76), (119, 76), (116, 73), (115, 41)], "#131d35")
    polygon([(118, 40), (179, 40), (181, 72), (118, 73)], "#a0b5a6")
    polygon([(121, 43), (176, 43), (178, 69), (121, 69)], "#0e303b")
    polygon([(121, 43), (176, 43), (176, 47), (121, 47)], "#2d6366")
    for x, color in [(124, "#f1947c"), (127, "#ffd17e"), (130, "#a9e0b6")]:
        line([(x, 45), (x + 1, 45)], color)
    line([(127, 52), (132, 56), (127, 60)], "#a6f6b9", 2)
    if phase % (math.tau / 4) < math.tau / 7:
        line([(136, 61), (141, 61)], "#b7ffca", 2)
    for x, y, size, shade in [(146, 52, 10, "#6dccac"), (159, 52, 10, "#5b958b"),
                              (146, 56, 6, "#ebc27a"), (155, 56, 15, "#83d9b7"),
                              (146, 60, 20, "#6dccac"), (148, 64, 10, "#49a797")]:
        line([(x, y), (x + size, y)], shade)
    polygon([(118, 73), (182, 72), (195, 80), (193, 82), (111, 82), (106, 79)], "#9aaea5")
    polygon([(122, 74), (177, 74), (184, 78), (115, 78)], "#3a5860")
    for x in range(120, 178, 4):
        line([(x, 75), (x + 1, 75)], "#a1b2a5")
        line([(x + 1, 77), (x + 2, 77)], "#829a92")
    line([(110, 81), (193, 81)], "#d5e2bc")
    line([(143, 79), (157, 79)], "#628b83")
    polygon([(197, 70), (205, 70), (204, 77), (198, 77)], "#fae0a4")
    line([(205, 71), (208, 71), (208, 74), (205, 74)], "#f6ce99")
    line([(198, 70), (204, 70)], "#a86355")
    steam_x = 201 + math.sin(phase * 2)
    line([(201, 68), (steam_x + 1, 66), (steam_x, 63)], "#cca3a0")


def greeting():
    overlay = Image.new("RGBA", (WIDTH * 3, HEIGHT * 3))
    draw = ImageDraw.Draw(overlay)
    serif = ImageFont.truetype(str(FONTS / "palab.ttf"), 55)
    mono = ImageFont.truetype(str(FONTS / "consola.ttf"), 19)
    draw.line((49, 33, 75, 33), fill="#edb18e", width=2)
    draw.polygon([(82, 33), (87, 29), (92, 33), (87, 37)], fill="#ffd290")
    for baseline, text in [(88, "Hello from"), (139, "the Delta.")]:
        draw.text((49, baseline + 3), text, font=serif, fill="#241930", anchor="ls")
        draw.text((46, baseline), text, font=serif, fill="#ffedd3", anchor="ls")
    draw.text((50, 165), "@facingshootingstar", font=mono, fill="#ffcb9f", stroke_width=1, stroke_fill="#3b2542", anchor="ls")
    width, height = overlay.size
    for x, y, dx, dy in [(14, 14, 1, 1), (width - 15, 14, -1, 1),
                          (14, height - 15, 1, -1), (width - 15, height - 15, -1, -1)]:
        draw.line([(x + dx * 14, y), (x, y), (x, y + dy * 14)], fill="#cb8f7c", width=2)
    return overlay


def render(base, overlay, index):
    phase = math.tau * index / FRAMES
    art = base.copy()
    draw = ImageDraw.Draw(art)
    render_water(draw, phase)
    dock(draw, phase)
    workstation(draw, phase)
    for x, y in [(38, 72), (53, 80), (84, 55), (192, 59), (239, 87), (278, 72), (302, 82)]:
        glow = math.sin(phase + x)
        if glow > -.35:
            draw.point((x + round(2 * glow), y), fill="#ffe2a4" if glow > .5 else "#d5a075")
    for edge, direction in [(0, 1), (319, -1)]:
        for i in range(9):
            x = edge + direction * i * 2
            draw.line([(x, 107), (x + direction * (i % 4 + 2), 98 + i // 2)], fill="#1b4652", width=2)
    art = art.resize(overlay.size, Image.Resampling.NEAREST)
    art.paste(overlay, (0, 0), overlay)
    return art


def main():
    base = Image.new("RGB", (WIDTH, HEIGHT))
    skyline(base)
    overlay = greeting()
    palette = render(base, overlay, 0).quantize(colors=192)
    frames = [render(base, overlay, i).quantize(palette=palette, dither=Image.Dither.NONE) for i in range(FRAMES)]
    frames[0].save(ASSETS / "delta-dev.gif", save_all=True, append_images=frames[1:],
                   duration=100, loop=0, optimize=True, disposal=1)


if __name__ == "__main__":
    main()
