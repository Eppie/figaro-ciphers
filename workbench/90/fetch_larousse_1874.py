#!/usr/bin/env python3
"""Preserve the Wikisource transcriptions of Larousse's 1874 dictionary.

The dictionary proper runs from scan page 17 (printed page 1) through scan
page 688 (printed page 672).  Fetching in MediaWiki API batches is both faster
and more reproducible than scraping rendered HTML.
"""

from __future__ import annotations

import argparse
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


API = "https://fr.wikisource.org/w/api.php"
PAGE_PREFIX = (
    "Page:Larousse dictionnaire complet de la langue française, 1874.djvu/"
)
FIRST_SCAN_PAGE = 17
LAST_SCAN_PAGE = 688
BATCH_SIZE = 50
USER_AGENT = "figaro-cipher-research/1.0 (local historical research)"


def fetch_json(parameters: dict[str, str], attempts: int = 6) -> dict:
    query = urllib.parse.urlencode(parameters)
    request = urllib.request.Request(
        f"{API}?{query}",
        headers={"User-Agent": USER_AGENT},
    )
    for attempt in range(attempts):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code != 429 or attempt == attempts - 1:
                raise
            retry_after = error.headers.get("Retry-After")
            delay = float(retry_after) if retry_after else 2 ** (attempt + 1)
            print(f"rate limited; retrying in {delay:g}s")
            time.sleep(delay)
    raise AssertionError("unreachable")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(
            "research/sources/dictionary-candidates/"
            "larousse-1874/wikisource-pages"
        ),
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="replace already-preserved page transcriptions",
    )
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)

    pages_to_fetch = [
        number
        for number in range(FIRST_SCAN_PAGE, LAST_SCAN_PAGE + 1)
        if args.force or not (args.output / f"{number:04d}.wiki").exists()
    ]

    for offset in range(0, len(pages_to_fetch), BATCH_SIZE):
        numbers = pages_to_fetch[offset : offset + BATCH_SIZE]
        titles = "|".join(f"{PAGE_PREFIX}{number}" for number in numbers)
        payload = fetch_json(
            {
                "action": "query",
                "format": "json",
                "formatversion": "2",
                "prop": "revisions",
                "rvprop": "ids|timestamp|content",
                "rvslots": "main",
                "titles": titles,
            }
        )

        returned: set[int] = set()
        for page in payload["query"]["pages"]:
            number = int(page["title"].rsplit("/", 1)[1])
            if page.get("missing"):
                metadata = {
                    "title": page["title"],
                    "missing": True,
                    "api": API,
                }
                (args.output / f"{number:04d}.missing.json").write_text(
                    json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8",
                )
                print(f"no transcription exists for scan page {number}")
                returned.add(number)
                continue
            revision = page["revisions"][0]
            content = revision["slots"]["main"]["content"]
            (args.output / f"{number:04d}.wiki").write_text(
                content,
                encoding="utf-8",
            )
            metadata = {
                "title": page["title"],
                "pageid": page["pageid"],
                "revid": revision["revid"],
                "parentid": revision.get("parentid"),
                "timestamp": revision.get("timestamp"),
                "api": API,
            }
            (args.output / f"{number:04d}.json").write_text(
                json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            returned.add(number)

        absent = set(numbers) - returned
        if absent:
            raise RuntimeError(f"API did not return scan pages: {sorted(absent)}")
        print(
            f"saved {numbers[0]}–{numbers[-1]} "
            f"({offset + len(numbers)}/{len(pages_to_fetch)})"
        )
        time.sleep(1.0)


if __name__ == "__main__":
    main()
