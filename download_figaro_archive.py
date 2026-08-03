#!/usr/bin/env python3
"""Mirror Didier Müller's Le Figaro cryptogram database for offline research.

The script downloads the complete solved and unsolved database views, extracts a
CSV/JSONL index, and saves every original clipping image referenced by the live
database. It uses only the Python standard library; Pillow is used for stronger
image verification when it is available.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import html
import json
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urljoin
from urllib.request import Request, urlopen


BASE_URL = "https://www.apprendre-en-ligne.net/crypto/Figaro/"
PAPER_URL = "https://www.apprendre-en-ligne.net/auteur/articles/HistoCrypt_2024.pdf"
USER_AGENT = (
    "FigaroCryptogramArchive/1.0 "
    "(personal historical research; one-time archival download)"
)

QUERY_COMMON = {
    "jour": "0",
    "mois": "0",
    "annee": "0",
    "auteur": "0",
    "auteur2": "0",
    "systeme": "0",
    "decrypt": "1",
    "table": "1",
    "Valider": "Afficher les petites annonces",
}

RECORD_RE = re.compile(
    r"<tr><td><b>(.*?)</B><BR>"
    r"<a href=([^ >]+\.jpg) target=new>"
    r"<img src=([^ >]+\.jpg) width=400></a></td><td>",
    re.IGNORECASE | re.DOTALL,
)


class TextExtractor(HTMLParser):
    """Turn the database's small HTML fragments into readable plain text."""

    BREAK_TAGS = {"br", "p", "div", "tr", "li"}
    CELL_TAGS = {"td", "th"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []

    def handle_starttag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        tag = tag.lower()
        if tag in self.BREAK_TAGS:
            self.parts.append("\n")
        elif tag in self.CELL_TAGS:
            self.parts.append("\t")

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() in self.BREAK_TAGS:
            self.parts.append("\n")

    def handle_data(self, data: str) -> None:
        self.parts.append(data)

    def text(self) -> str:
        value = "".join(self.parts).replace("\xa0", " ")
        lines = []
        for line in value.splitlines():
            line = re.sub(r"[ \t]+", " ", line).strip()
            if line:
                lines.append(line)
        return "\n".join(lines)


def fragment_to_text(fragment: str) -> str:
    parser = TextExtractor()
    parser.feed(fragment)
    parser.close()
    return parser.text()


def request_bytes(
    url: str,
    *,
    data: bytes | None = None,
    timeout: int = 90,
    attempts: int = 4,
) -> tuple[bytes, str]:
    last_error: Exception | None = None
    for attempt in range(1, attempts + 1):
        try:
            request = Request(
                url,
                data=data,
                headers={
                    "User-Agent": USER_AGENT,
                    "Accept": "*/*",
                },
            )
            with urlopen(request, timeout=timeout) as response:
                body = response.read()
                content_type = response.headers.get_content_type()
                return body, content_type
        except (HTTPError, URLError, TimeoutError, OSError) as exc:
            last_error = exc
            if attempt < attempts:
                time.sleep(min(2**attempt, 8))
    raise RuntimeError(f"Failed after {attempts} attempts: {url}") from last_error


def decode_site_html(body: bytes) -> str:
    # The site declares and serves its pages as ISO-8859-1.
    return body.decode("iso-8859-1")


def offline_html(document: str) -> str:
    """Convert a database result page to UTF-8 and local supporting assets."""

    document = document.replace(
        "<head>", '<head>\n<meta charset="utf-8">', 1
    )
    document = document.replace('href="../style.css"', 'href="style.css"')
    document = document.replace("href=../style.css", "href=style.css")
    return document


def write_bytes(path: Path, body: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".part")
    temporary.write_bytes(body)
    os.replace(temporary, path)


def write_text(path: Path, text: str) -> None:
    write_bytes(path, text.encode("utf-8"))


def fetch_database_view(*, solved: bool, unsolved: bool) -> str:
    fields = dict(QUERY_COMMON)
    if solved:
        fields["break"] = "1"
    if unsolved:
        fields["unbreak"] = "1"
    body, content_type = request_bytes(
        urljoin(BASE_URL, "annonces.php"),
        data=urlencode(fields).encode("ascii"),
        timeout=180,
    )
    if content_type not in {"text/html", "text/plain"}:
        raise RuntimeError(f"Unexpected database content type: {content_type}")
    return decode_site_html(body)


def record_paths(document: str) -> list[str]:
    paths: list[str] = []
    for match in RECORD_RE.finditer(document):
        link_path, image_path = match.group(2), match.group(3)
        if link_path != image_path:
            raise RuntimeError(
                f"Clipping link and embedded image differ: {link_path!r}, "
                f"{image_path!r}"
            )
        paths.append(link_path)
    return paths


def parse_records(
    document: str, solved_paths: set[str], unsolved_paths: set[str]
) -> list[dict[str, str]]:
    matches = list(RECORD_RE.finditer(document))
    records: list[dict[str, str]] = []

    for index, match in enumerate(matches):
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(document)
        body = document[start:end]
        solution_html, separator, details_html = body.partition("</td></td><td>")
        if not separator:
            raise RuntimeError(f"Could not split record cells for {match.group(2)}")
        # The outer database row closes after any nested deciphering table rows.
        details_html = details_html.rsplit("</td></tr>", 1)[0]

        image_path = match.group(2)
        if image_path in solved_paths and image_path in unsolved_paths:
            raise RuntimeError(f"Record appears in both status sets: {image_path}")
        if image_path in solved_paths:
            status = "solved"
        elif image_path in unsolved_paths:
            status = "unsolved"
        else:
            raise RuntimeError(f"Record has no status: {image_path}")

        stem = Path(image_path).stem
        # Most files use YYYYMMDD-IDENTIFIER, while a few older entries put an
        # a/b/c disambiguator directly after the date (for example,
        # 18890222a-MIG.jpg).
        date_match = re.fullmatch(r"(\d{8})(.*)", stem)
        if not date_match:
            raise RuntimeError(f"Unexpected clipping filename: {image_path}")
        raw_date = date_match.group(1)
        identifier = date_match.group(2).lstrip("-")
        iso_date = datetime.strptime(raw_date, "%Y%m%d").date().isoformat()

        records.append(
            {
                "record_id": stem,
                "date": iso_date,
                "date_label_fr": fragment_to_text(match.group(1)),
                "identifier": identifier,
                "status": status,
                "image_path": image_path,
                "image_url": urljoin(BASE_URL, image_path),
                "solution_or_note": fragment_to_text(solution_html),
                "cipher_details": fragment_to_text(details_html),
            }
        )
    return records


def valid_jpeg_header(data: bytes) -> bool:
    return len(data) >= 4 and data[:3] == b"\xff\xd8\xff"


def verify_image(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    if not valid_jpeg_header(data):
        raise RuntimeError(f"Not a JPEG image: {path}")

    try:
        from PIL import Image  # type: ignore

        with Image.open(path) as image:
            image.verify()
        with Image.open(path) as image:
            width, height = image.size
    except ImportError:
        # Minimal SOF marker scan when Pillow is not installed.
        width, height = jpeg_dimensions(data)

    if width <= 0 or height <= 0:
        raise RuntimeError(f"Invalid JPEG dimensions: {path}")
    return width, height


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    sof_markers = {
        0xC0,
        0xC1,
        0xC2,
        0xC3,
        0xC5,
        0xC6,
        0xC7,
        0xC9,
        0xCA,
        0xCB,
        0xCD,
        0xCE,
        0xCF,
    }
    position = 2
    while position + 8 < len(data):
        if data[position] != 0xFF:
            position += 1
            continue
        while position < len(data) and data[position] == 0xFF:
            position += 1
        if position >= len(data):
            break
        marker = data[position]
        position += 1
        if marker in {0xD8, 0xD9} or 0xD0 <= marker <= 0xD7:
            continue
        if position + 2 > len(data):
            break
        segment_length = int.from_bytes(data[position : position + 2], "big")
        if segment_length < 2 or position + segment_length > len(data):
            break
        if marker in sof_markers:
            height = int.from_bytes(data[position + 3 : position + 5], "big")
            width = int.from_bytes(data[position + 5 : position + 7], "big")
            return width, height
        position += segment_length
    raise RuntimeError("JPEG contains no readable size marker")


def download_clipping(output_root: Path, image_path: str) -> tuple[str, int, int, int]:
    destination = output_root / image_path
    if destination.exists():
        try:
            width, height = verify_image(destination)
            return image_path, destination.stat().st_size, width, height
        except Exception:
            # Replace an incomplete or corrupt previous download.
            pass

    body, content_type = request_bytes(
        urljoin(BASE_URL, image_path), timeout=90, attempts=5
    )
    if content_type not in {"image/jpeg", "image/jpg", "application/octet-stream"}:
        raise RuntimeError(
            f"Unexpected content type for {image_path}: {content_type}"
        )
    if not valid_jpeg_header(body):
        raise RuntimeError(f"Downloaded body is not JPEG data: {image_path}")
    write_bytes(destination, body)
    width, height = verify_image(destination)
    return image_path, len(body), width, height


def download_clippings(
    output_root: Path, paths: list[str], workers: int
) -> dict[str, tuple[int, int, int]]:
    results: dict[str, tuple[int, int, int]] = {}
    failures: list[tuple[str, Exception]] = []
    completed = 0
    total = len(paths)

    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {
            executor.submit(download_clipping, output_root, path): path
            for path in paths
        }
        for future in as_completed(futures):
            path = futures[future]
            try:
                result_path, byte_count, width, height = future.result()
                results[result_path] = (byte_count, width, height)
            except Exception as exc:
                failures.append((path, exc))
            completed += 1
            if completed % 100 == 0 or completed == total:
                print(
                    f"  clippings: {completed}/{total} processed "
                    f"({len(failures)} failures)",
                    flush=True,
                )

    if failures:
        sample = "\n".join(f"  {path}: {exc}" for path, exc in failures[:20])
        raise RuntimeError(
            f"{len(failures)} clipping downloads failed:\n{sample}"
        )
    return results


def write_record_indexes(
    output_root: Path,
    records: list[dict[str, str]],
    image_info: dict[str, tuple[int, int, int]],
) -> None:
    enriched: list[dict[str, str | int]] = []
    for record in records:
        byte_count, width, height = image_info[record["image_path"]]
        enriched.append(
            {
                **record,
                "image_bytes": byte_count,
                "image_width": width,
                "image_height": height,
                "image_sha256": sha256_file(output_root / record["image_path"]),
            }
        )

    fieldnames = list(enriched[0].keys())
    csv_path = output_root / "records.csv"
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(enriched)

    jsonl_path = output_root / "records.jsonl"
    with jsonl_path.open("w", encoding="utf-8") as handle:
        for record in enriched:
            handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True))
            handle.write("\n")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_manifest(output_root: Path) -> None:
    manifest_path = output_root / "SHA256SUMS"
    files = sorted(
        path
        for path in output_root.rglob("*")
        if path.is_file()
        and path != manifest_path
        and not path.name.endswith(".part")
    )
    lines = [
        f"{sha256_file(path)}  {path.relative_to(output_root).as_posix()}"
        for path in files
    ]
    write_text(manifest_path, "\n".join(lines) + "\n")


def fetch_supporting_files(output_root: Path) -> None:
    html_files = {
        "source-home.html": urljoin(BASE_URL, "index.php"),
        "cipher-systems.html": urljoin(BASE_URL, "codes.php"),
        "how-to-contribute.html": urljoin(BASE_URL, "contribuer.html"),
    }
    binary_files = {
        "style.css": urljoin(BASE_URL, "../style.css"),
        "petite_corresp2.jpg": urljoin(BASE_URL, "petite_corresp2.jpg"),
        "enveloppe.jpg": urljoin(BASE_URL, "enveloppe.jpg"),
        "HistoCrypt_2024.pdf": PAPER_URL,
    }

    for name, url in html_files.items():
        body, _ = request_bytes(url)
        write_text(output_root / name, offline_html(decode_site_html(body)))
    for name, url in binary_files.items():
        body, _ = request_bytes(url)
        write_bytes(output_root / name, body)

    if not (output_root / "HistoCrypt_2024.pdf").read_bytes().startswith(b"%PDF-"):
        raise RuntimeError("The downloaded research paper is not a PDF")


def write_archive_readme(
    output_root: Path, total: int, solved: int, unsolved: int
) -> None:
    timestamp = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    text = f"""# Le Figaro encrypted classified advertisements

Offline snapshot of Didier Müller's database, downloaded {timestamp}.

- Total records and original clipping images: {total}
- Solved: {solved}
- Unsolved: {unsolved}
- Date range: 1875–1900

Open `all.html`, `solved.html`, or `unsolved.html` in a browser. The database is
also indexed in UTF-8 as `records.csv` and `records.jsonl`. Every database record
maps to a local JPEG through its `image_path` field.

`SHA256SUMS` covers the complete archive. To verify it from this directory:

```sh
shasum -a 256 -c SHA256SUMS
```

Sources:

- Database: {BASE_URL}
- Research paper: {PAPER_URL}

The source database is an ongoing decipherment project. Re-running
`../download_figaro_archive.py` refreshes this local snapshot without
re-downloading clipping images that already pass integrity checks.
"""
    write_text(output_root / "README.md", text)


def validate_sets(
    all_paths: list[str], solved_paths: list[str], unsolved_paths: list[str]
) -> None:
    all_set = set(all_paths)
    solved_set = set(solved_paths)
    unsolved_set = set(unsolved_paths)
    if len(all_paths) != len(all_set):
        raise RuntimeError("The all-record view contains duplicate clipping paths")
    if len(solved_paths) != len(solved_set):
        raise RuntimeError("The solved view contains duplicate clipping paths")
    if len(unsolved_paths) != len(unsolved_set):
        raise RuntimeError("The unsolved view contains duplicate clipping paths")
    if solved_set & unsolved_set:
        raise RuntimeError("Solved and unsolved result sets overlap")
    if solved_set | unsolved_set != all_set:
        missing = all_set - (solved_set | unsolved_set)
        extra = (solved_set | unsolved_set) - all_set
        raise RuntimeError(
            f"Status views do not partition all records; "
            f"missing={len(missing)}, extra={len(extra)}"
        )


def count_claim_from_home(home_html: str) -> int | None:
    match = re.search(
        r"Il y a\s*<b>\s*(\d+)\s+petites annonces</b>",
        home_html,
        flags=re.IGNORECASE,
    )
    return int(match.group(1)) if match else None


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).resolve().parent / "archive",
        help="archive directory (default: ./archive)",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=6,
        help="simultaneous clipping downloads (default: 6)",
    )
    args = parser.parse_args(list(argv) if argv is not None else None)
    if not 1 <= args.workers <= 16:
        parser.error("--workers must be between 1 and 16")

    output_root = args.output.resolve()
    output_root.mkdir(parents=True, exist_ok=True)

    print("Fetching complete database views...", flush=True)
    all_html = fetch_database_view(solved=True, unsolved=True)
    solved_html = fetch_database_view(solved=True, unsolved=False)
    unsolved_html = fetch_database_view(solved=False, unsolved=True)
    all_paths = record_paths(all_html)
    solved_paths = record_paths(solved_html)
    unsolved_paths = record_paths(unsolved_html)
    validate_sets(all_paths, solved_paths, unsolved_paths)
    print(
        f"  records: {len(all_paths)} total, {len(solved_paths)} solved, "
        f"{len(unsolved_paths)} unsolved",
        flush=True,
    )

    records = parse_records(all_html, set(solved_paths), set(unsolved_paths))
    if len(records) != len(all_paths):
        raise RuntimeError("Parsed record count does not match clipping count")

    write_text(output_root / "all.html", offline_html(all_html))
    write_text(output_root / "solved.html", offline_html(solved_html))
    write_text(output_root / "unsolved.html", offline_html(unsolved_html))

    print("Fetching source documentation and supporting files...", flush=True)
    fetch_supporting_files(output_root)
    home_html = (output_root / "source-home.html").read_text(encoding="utf-8")
    claimed_total = count_claim_from_home(home_html)
    if claimed_total is not None and claimed_total != len(records):
        raise RuntimeError(
            f"Homepage claims {claimed_total} records, but query returned "
            f"{len(records)}"
        )

    print("Downloading and validating every original clipping image...", flush=True)
    image_info = download_clippings(output_root, all_paths, args.workers)
    if set(image_info) != set(all_paths):
        raise RuntimeError("Local image set does not match database record set")

    print("Writing machine-readable indexes and checksums...", flush=True)
    write_record_indexes(output_root, records, image_info)
    provenance = {
        "archived_at_utc": datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat(),
        "database_url": BASE_URL,
        "paper_url": PAPER_URL,
        "records_total": len(records),
        "records_solved": len(solved_paths),
        "records_unsolved": len(unsolved_paths),
        "clipping_images": len(image_info),
        "status_partition_verified": True,
        "all_clipping_images_verified": True,
    }
    write_text(
        output_root / "provenance.json",
        json.dumps(provenance, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
    )
    write_archive_readme(
        output_root, len(records), len(solved_paths), len(unsolved_paths)
    )
    write_manifest(output_root)

    total_bytes = sum((output_root / path).stat().st_size for path in all_paths)
    print(
        f"Complete: {len(image_info)} verified clipping images "
        f"({total_bytes / (1024 * 1024):.1f} MiB) in {output_root}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("\nInterrupted; re-run to resume.", file=sys.stderr)
        raise SystemExit(130)
