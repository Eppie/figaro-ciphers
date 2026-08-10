#!/usr/bin/env python3
"""List compact French dictionary scans in the Internet Archive catalogue.

The 77/90 coordinates range through ``701:xx`` and the contextual cribs put
``vie`` there, so a plausible printed-page source should normally have about
700 lexical pages.  This catalogue screen is deliberately generous about scan
front matter and therefore filters on 650--850 scanned images by default.

It is only a discovery aid.  A catalogue page count cannot establish a source;
the diagnostic coordinates still have to be checked against the printed scan.
"""

from __future__ import annotations

import argparse
import json
from urllib.parse import urlencode
from urllib.request import urlopen


API = "https://archive.org/advancedsearch.php"
DEFAULT_QUERY = (
    'mediatype:texts AND language:(fre OR french) AND '
    'date:[1800-01-01 TO 1879-12-31] AND title:dictionnaire'
)


def first(value: object) -> str:
    if isinstance(value, list):
        return " / ".join(str(item) for item in value)
    return "" if value is None else str(value)


def fetch(query: str, rows: int) -> list[dict[str, object]]:
    parameters = {
        "q": query,
        "fl[]": [
            "identifier",
            "title",
            "creator",
            "date",
            "year",
            "imagecount",
            "description",
        ],
        "rows": rows,
        "page": 1,
        "output": "json",
    }
    url = API + "?" + urlencode(parameters, doseq=True)
    with urlopen(url, timeout=60) as response:
        payload = json.load(response)
    return payload["response"]["docs"]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--query", default=DEFAULT_QUERY)
    parser.add_argument("--rows", type=int, default=2_000)
    parser.add_argument("--min-images", type=int, default=650)
    parser.add_argument("--max-images", type=int, default=850)
    args = parser.parse_args()

    documents = fetch(args.query, args.rows)
    matches: list[tuple[int, str, str, str, str]] = []
    for document in documents:
        try:
            images = int(first(document.get("imagecount")))
        except ValueError:
            continue
        if not args.min_images <= images <= args.max_images:
            continue
        identifier = first(document.get("identifier"))
        date = first(document.get("date")) or first(document.get("year"))
        title = " ".join(first(document.get("title")).split())
        creator = " ".join(first(document.get("creator")).split())
        matches.append((images, date, identifier, title, creator))

    for images, date, identifier, title, creator in sorted(matches):
        print(f"{images:4d}\t{date[:10]:10s}\t{identifier}\t{title}\t{creator}")
    print(f"{len(matches)} candidates from {len(documents)} records")


if __name__ == "__main__":
    main()
