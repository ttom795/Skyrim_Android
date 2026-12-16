import requests
from pathlib import Path
from urllib.parse import quote

OWNER = "ttom795"
REPO = "Skyrim_Android"
README = Path("README.md")
START = "<!-- DOWNLOAD_STATS_START -->"
END = "<!-- DOWNLOAD_STATS_END -->"

releases = []
page = 1

while True:
    response = requests.get(
        f"https://api.github.com/repos/{OWNER}/{REPO}/releases",
        params={"per_page": 100, "page": page},
        timeout=30
    )
    response.raise_for_status()
    batch = response.json()
    releases.extend(batch)
    if len(batch) < 100:
        break
    page += 1

total = 0
rows = []

for release in releases:
    count = sum(asset["download_count"] for asset in release["assets"])
    total += count
    name = (release["name"] or release["tag_name"]).replace("|", "\\|")
    rows.append(f"| {name} | {count:,} |")

badge = f"https://img.shields.io/badge/Release%20Downloads-{quote(f'{total:,}')}-blue"

content = [
    START,
    f"![Release Downloads]({badge})",
    "",
    "| Release | Downloads |",
    "|---|---:|",
    *rows,
    "",
    f"**Total downloads: {total:,}**",
    END
]

readme = README.read_text(encoding="utf-8")

if START in readme and END in readme:
    before, remainder = readme.split(START, 1)
    _, after = remainder.split(END, 1)
    readme = before.rstrip() + "\n\n" + "\n".join(content) + after
else:
    readme = readme.rstrip() + "\n\n" + "\n".join(content) + "\n"

README.write_text(readme, encoding="utf-8")
print(f"Updated download statistics: {total:,}")
