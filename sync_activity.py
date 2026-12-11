"""Snapshot the public contribution calendar and featured project commits."""

import argparse
from datetime import date, timedelta
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen


OWNER = "facingshootingstar"
PROJECTS = ("fossil-vault", "PromptForge", "CLIForge")
DESTINATION = Path(__file__).parent / "docs" / "activity-data.js"


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}
        self.tooltips = {}
        self.tooltip = None

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == "td" and "data-date" in attrs and "data-level" in attrs:
            self.days[attrs["id"]] = (attrs["data-date"], int(attrs["data-level"]))
        if tag == "tool-tip":
            self.tooltip = attrs.get("for")

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.tooltip = None

    def handle_data(self, text):
        if not self.tooltip:
            return
        found = re.search(r"\b(No|[\d,]+) contributions? on\b", text, re.IGNORECASE)
        if found:
            number = found.group(1).replace(",", "")
            self.tooltips[self.tooltip] = int(number) if number.isdecimal() else 0


def get(url):
    request = Request(url, headers={"User-Agent": "delta-profile-activity-snapshot"})
    with urlopen(request, timeout=20) as response:
        return response.read().decode("utf-8")


def contribution_days(through, *, from_date=None):
    start = from_date or (date.fromisoformat(through) - timedelta(days=364)).isoformat()
    url = f"https://github.com/users/{OWNER}/contributions"
    if from_date:
        url += f"?from={start}&to={through}"
    parser = Calendar()
    parser.feed(get(url))
    days = sorted(({"date": day, "level": level, "count": parser.tooltips[tooltip]}
                   for tooltip, (day, level) in parser.days.items() if start <= day <= through),
                  key=lambda entry: entry["date"])
    if not days or days[0]["date"] != start or days[-1]["date"] != through:
        raise ValueError("GitHub did not return the requested calendar date range.")
    for earlier, later in zip(days, days[1:]):
        if date.fromisoformat(later["date"]) - date.fromisoformat(earlier["date"]) != timedelta(days=1):
            raise ValueError("GitHub returned a calendar with missing dates.")
    return days


def recent_activity():
    commits = []
    for repo in PROJECTS:
        entries = json.loads(get(f"https://api.github.com/repos/{OWNER}/{repo}/commits?author={OWNER}&per_page=1"))
        for entry in entries:
            commits.append({"repo": repo, "sha": entry["sha"], "date": entry["commit"]["author"]["date"]})
    return sorted(commits, key=lambda entry: entry["date"], reverse=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("through", type=lambda value: date.fromisoformat(value).isoformat())
    through = parser.parse_args().through
    data = {"through": through, "days": contribution_days(through), "recent": recent_activity()}
    DESTINATION.write_text(f"window.deltaActivity = {json.dumps(data, separators=(',', ':'))};\n", encoding="utf-8")
    count = sum(day["count"] for day in data["days"])
    print(f"Saved {len(data['days'])} public days, {count:,} contributions, {len(data['recent'])} public commit links.")


if __name__ == "__main__":
    main()
