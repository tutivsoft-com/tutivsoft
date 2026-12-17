"""Check macOS landing pages against the guides' declared site paths."""

import re
from pathlib import Path
from urllib.parse import urljoin


def page(path):
    _, front, body = path.read_text(encoding="utf-8").split("---", 2)
    route = re.search(r"^permalink: (\S+)$", front, re.MULTILINE)
    if not route:
        raise ValueError(f"Missing permalink in {path}")
    return route[1], body


for product in ("alberes", "sangay"):
    folder = Path("apps/macos") / product
    base, body = page(folder / "index.md")
    guide, _ = page(folder / "documentation.md")
    links = re.findall(r"\]\(([^)]+)\)", body)
    local = [urljoin(base, link) for link in links if not link.startswith("https://")]
    if local.count(guide) != 2:
        raise ValueError(f"Expected both {product} guide links to open {guide}")
    downloads = [link for link in local if link.endswith(".dmg")]
    if len(downloads) != 2 or len(set(downloads)) != 1:
        raise ValueError(f"Expected two matching {product} download links")
    for asset in downloads + re.findall(r'<img src="([^"]+)"', body):
        path = Path(urljoin(base, asset).lstrip("/"))
        if not path.is_file():
            raise FileNotFoundError(path)
    print(f"{product} guide, downloads and gallery OK")
