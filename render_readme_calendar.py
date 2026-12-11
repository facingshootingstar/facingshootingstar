"""Render the profile README heatmap from the public activity snapshot."""

from datetime import date
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).parent
FONT_DIR = Path(r"C:\Windows\Fonts")
COLORS = ("#372b4d", "#2f736d", "#51b394", "#d6c87a", "#ffbe75")


def font(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), size)


def main():
    source = (ROOT / "docs" / "activity-data.js").read_text(encoding="utf-8").strip()
    snapshot = json.loads(source.removeprefix("window.deltaActivity = ").removesuffix(";"))
    days = snapshot["days"]
    dates = [date.fromisoformat(entry["date"]) for entry in days]
    day_offset = (dates[0].weekday() + 1) % 7
    total = sum(entry["count"] for entry in days)

    canvas = Image.new("RGB", (900, 216), "#211b36")
    draw = ImageDraw.Draw(canvas)
    draw.rectangle((1, 1, 898, 214), outline="#6f547d", width=2)
    for x in range(12, 887, 14):
        draw.line((x, 210, x + 5, 210), fill="#614565", width=2)
    draw.polygon([(22, 28), (27, 23), (32, 28), (27, 33)], fill="#ffbb76")
    draw.text((42, 36), "Contribution calendar", font=font("palab.ttf", 25), fill="#fff1d8", anchor="ls")
    mono = font("consola.ttf", 15)
    draw.text((875, 35), f"{total:,} contributions", font=mono, fill="#ffbb76", anchor="rs")
    month = None
    for index, (when, day) in enumerate(zip(dates, days)):
        week, row = divmod(day_offset + index, 7)
        x, y = 55 + 15 * week, 67 + 15 * row
        if when.month != month:
            draw.text((x, 60), when.strftime("%b"), font=mono, fill="#d7bdd8", anchor="ls")
            month = when.month
        draw.rectangle((x, y, x + 11, y + 11), fill=COLORS[day["level"]])
    for label, row in (("Mon", 1), ("Wed", 3), ("Fri", 5)):
        draw.text((18, 72 + 15 * row), label, font=mono, fill="#d7bdd8", anchor="lm")
    draw.text((23, 194), "Public GitHub snapshot", font=mono, fill="#d7bdd8", anchor="lm")
    draw.text((724, 194), "Less", font=mono, fill="#d7bdd8", anchor="lm")
    for index, color in enumerate(COLORS):
        x = 763 + 15 * index
        draw.rectangle((x, 188, x + 11, 199), fill=color)
    draw.text((843, 194), "More", font=mono, fill="#d7bdd8", anchor="lm")
    canvas.save(ROOT / "assets" / "river-calendar.png", optimize=True)


if __name__ == "__main__":
    main()
