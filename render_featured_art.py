"""Draw pixel-art covers for the three featured README projects."""

from pathlib import Path

from PIL import Image

from render_site_art import lantern, scenery


ASSETS = Path(__file__).parent / "assets"


def arena():
    art, draw = scenery("142a38", "246e68", "58a688", "243953", "337c7a", 127)
    draw.polygon([(31, 47), (109, 34), (149, 48), (149, 75), (73, 87), (31, 73)], fill="#172436")
    draw.polygon([(31, 47), (109, 34), (149, 48), (72, 64)], fill="#83bfa0")
    draw.polygon([(31, 47), (72, 64), (72, 83), (31, 68)], fill="#315853")
    draw.polygon([(72, 64), (149, 48), (149, 67), (72, 83)], fill="#47816c")
    draw.polygon([(47, 48), (108, 38), (135, 48), (74, 59)], fill="#286f62")
    draw.line([(47, 48), (108, 38), (135, 48), (74, 59), (47, 48)], fill="#eff0bf", width=1)
    draw.line([(77, 43), (105, 54)], fill="#eff0bf", width=1)
    draw.line([(60, 53), (120, 43)], fill="#c2d9a4", width=1)
    draw.line([(79, 37), (79, 45), (108, 55), (108, 47)], fill="#3b4355", width=2)
    draw.line([(79, 37), (108, 47)], fill="#fff0b8", width=2)
    for x, y in [(30, 44), (150, 43)]:
        draw.line((x, y - 17, x, y + 19), fill="#584355", width=2)
        lantern(draw, x + 2, y - 10)
    draw.line((81, 73, 134, 62), fill="#a8d1a2")
    draw.line((81, 77, 134, 66), fill="#7fb897")
    return art


def flappy():
    art, draw = scenery("341c44", "9a4c6d", "eb9c6f", "45284b", "ad7181", 127)
    draw.line([(20, 62), (42, 57), (59, 59), (81, 55)], fill="#c57c82")
    draw.line([(20, 67), (46, 62), (66, 64)], fill="#935d78")
    draw.polygon([(49, 56), (60, 51), (66, 44), (73, 43), (86, 35), (95, 37),
                  (89, 57), (100, 65), (91, 69), (76, 65), (66, 68), (53, 65)], fill="#29243e")
    draw.polygon([(51, 54), (61, 50), (68, 44), (76, 44), (90, 35), (97, 36),
                  (89, 57), (98, 63), (91, 65), (75, 61), (63, 64), (52, 61)], fill="#ffcb89")
    draw.polygon([(66, 58), (75, 48), (89, 45), (84, 56), (76, 61)], fill="#ac5f63")
    draw.rectangle((56, 53, 66, 56), fill="#65547a")
    draw.line((58, 53, 63, 53), fill="#b7dfd0")
    for x, y in [(112, 48), (133, 57), (148, 43), (160, 54)]:
        draw.line((x - 6, y, x + 2, y), fill="#ed967e", width=2)
        draw.point((x + 2, y), fill="#ffe8a5")
    return art


def crash():
    art, draw = scenery("1e2142", "514981", "8b7cba", "2b3456", "68648f", 131)
    # Three input roads converge on the held-out evaluation screen.
    routes = [([(7, 72), (35, 65), (54, 55), (89, 54)], "#ffbe80"),
              ([(8, 82), (38, 77), (59, 64), (90, 55)], "#a5e3bd"),
              ([(37, 92), (52, 80), (66, 65), (90, 55)], "#c9a8f1")]
    for path, color in routes:
        draw.line(path, fill="#232240", width=7)
        draw.line(path, fill=color, width=2)
        for x, y in path[1:-1]:
            draw.rectangle((x - 1, y - 1, x + 1, y + 1), fill="#fff0c9")
    draw.rectangle((85, 29, 158, 67), fill="#1f223e", outline="#bcafe1", width=2)
    draw.rectangle((89, 33, 154, 63), fill="#293957")
    for x in (100, 111, 122, 133, 144):
        draw.line((x, 38, x, 60), fill="#415374")
    for y in (39, 49, 59):
        draw.line((94, y, 149, y), fill="#415374")
    draw.line([(95, 58), (109, 51), (122, 53), (135, 40), (148, 38)], fill="#a5e3bd", width=2)
    draw.line([(96, 58), (111, 56), (124, 47), (137, 50), (149, 45)], fill="#ffbe80", width=2)
    draw.line((82, 70, 160, 70), fill="#d3c7ed", width=2)
    lantern(draw, 169, 57)
    return art


if __name__ == "__main__":
    for name, scene in [("arena3", arena), ("flappy-boeing", flappy), ("crash-transfer", crash)]:
        art = scene()
        art = art.resize((art.width * 2, art.height * 2), Image.Resampling.NEAREST)
        art.save(ASSETS / f"project-{name}.png", optimize=True)
