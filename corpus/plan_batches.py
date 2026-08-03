#!/usr/bin/env python3
"""Select untranscribed unsolved records and partition them into agent batches.

Target = every record the archive lists as ``unsolved`` that does not already
have a full, image-checked ciphertext transcription in a workbench dossier.

Two dossiers are deliberately treated as *not* transcribed: ``yves`` holds only
short verification probes and ``r_18760810`` only four check fragments, so their
advertisements still need a complete diplomatic reading.
"""

from __future__ import annotations

import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
WORKBENCH = ROOT / "workbench"

# Dossiers whose stored ciphertext is fragmentary rather than complete.
PROBE_ONLY = {"yves", "r_18760810"}

# OCR is a locating aid, never a transcription, so ocr/ trees are ignored here.
SKIP_PARTS = {"ocr", "adjacent_ocr", "landais-ocr", "__pycache__"}

MAX_BATCH = 14
# Families smaller than this are pooled into mixed per-year batches.
MIN_FAMILY_BATCH = 5


def load_records() -> dict[str, dict]:
    records: dict[str, dict] = {}
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            record = json.loads(line)
            records[record["record_id"]] = record
    return records


def dossier_sources(dossier: Path) -> set[str]:
    """Record ids pinned by a dossier's source-sha256.txt image paths."""
    manifest = dossier / "source-sha256.txt"
    if not manifest.is_file():
        return set()
    return set(re.findall(r"archive/\d{4}/([^/\s]+)\.jpg", manifest.read_text()))


def transcribed_ids(records: dict[str, dict]) -> tuple[set[str], list[str]]:
    """Return record ids with a full ciphertext transcription, plus warnings."""
    by_date: dict[str, list[str]] = defaultdict(list)
    for record_id, record in records.items():
        by_date[record["date"]].append(record_id)

    covered: set[str] = set()
    warnings: list[str] = []

    for dossier in sorted(p for p in WORKBENCH.iterdir() if p.is_dir()):
        if dossier.name in PROBE_ONLY:
            continue
        pinned = dossier_sources(dossier)
        local: set[str] = set()

        for tsv in dossier.glob("*.tsv"):
            with tsv.open(encoding="utf-8", newline="") as stream:
                for row in csv.DictReader(stream, delimiter="\t"):
                    record_id = (row.get("record_id") or "").strip()
                    if record_id in records:
                        local.add(record_id)

        for script in dossier.glob("*.py"):
            if any(part in SKIP_PARTS for part in script.parts):
                continue
            text = script.read_text(encoding="utf-8")
            for record_id in records:
                if f'"{record_id}"' in text or f"'{record_id}'" in text:
                    local.add(record_id)
            # Date-keyed dicts: resolve within this dossier only.  Some
            # families have two advertisements on one date and distinguish
            # them in a key such as ``1887-01-13 / 6``.  Preserve that printed
            # identifier before falling back to the older date-only logic.
            slug = re.sub(r"[^a-z0-9]", "", dossier.name.lower())
            dated_keys = set(
                re.findall(
                    r'["\'](\d{4}-\d{2}-\d{2})(?:\s*/\s*([^"\']+?))?["\']',
                    text,
                )
            )
            for date, printed_identifier in dated_keys:
                candidates = by_date.get(date, [])
                if printed_identifier:
                    exact = [
                        candidate
                        for candidate in candidates
                        if records[candidate]["identifier"].strip().casefold()
                        == printed_identifier.strip().casefold()
                    ]
                    if exact:
                        local.update(exact)
                        continue
                if len(candidates) == 1:
                    local.add(candidates[0])
                    continue
                narrowed = [c for c in candidates if c in pinned]
                if not narrowed:
                    # Dossiers without a source manifest: match the printed label
                    # in the record id against the dossier slug.
                    narrowed = [
                        c
                        for c in candidates
                        if re.sub(r"[^a-z0-9]", "", c.split("-", 1)[-1].lower()) == slug
                    ]
                if narrowed:
                    local.update(narrowed)
                elif candidates:
                    warnings.append(
                        f"{dossier.name}: ambiguous date {date} -> {candidates}"
                    )

        covered |= local

    return covered, warnings


def batch_key(record: dict) -> str:
    """Group ads by printed label; unlabelled ads group by year instead."""
    identifier = record["identifier"].strip()
    if not identifier:
        return f"_blank_{record['date'][:4]}"
    return identifier


def main() -> None:
    records = load_records()
    unsolved = {k: v for k, v in records.items() if v["status"] == "unsolved"}
    covered, warnings = transcribed_ids(records)

    targets = sorted(set(unsolved) - covered)
    groups: dict[str, list[str]] = defaultdict(list)
    for record_id in targets:
        groups[batch_key(unsolved[record_id])].append(record_id)

    # Small families would waste an agent run; pool them into per-year batches,
    # keeping same-label ads adjacent inside the pooled batch.
    batches: list[dict] = []
    pooled: dict[str, list[str]] = defaultdict(list)
    for key, ids in sorted(groups.items()):
        ids.sort(key=lambda r: unsolved[r]["date"])
        if len(ids) < MIN_FAMILY_BATCH:
            for record_id in ids:
                pooled[f"_misc_{unsolved[record_id]['date'][:4]}"].append(record_id)
            continue
        for start in range(0, len(ids), MAX_BATCH):
            batches.append({"group": key, "record_ids": ids[start : start + MAX_BATCH]})

    for key, ids in sorted(pooled.items()):
        ids.sort(key=lambda r: (unsolved[r]["identifier"], unsolved[r]["date"]))
        for start in range(0, len(ids), MAX_BATCH):
            batches.append({"group": key, "record_ids": ids[start : start + MAX_BATCH]})

    for index, batch in enumerate(batches, start=1):
        batch["batch_id"] = f"b{index:03d}"
        batch["records"] = [
            {
                "record_id": r,
                "date": unsolved[r]["date"],
                "identifier": unsolved[r]["identifier"],
                "image_path": unsolved[r]["image_path"],
                "image_sha256": unsolved[r]["image_sha256"],
                "size": f"{unsolved[r]['image_width']}x{unsolved[r]['image_height']}",
            }
            for r in batch.pop("record_ids")
        ]

    payload = {
        "unsolved_total": len(unsolved),
        "already_transcribed": len(set(unsolved) & covered),
        "targets": len(targets),
        "batches": batches,
        "max_batch": MAX_BATCH,
    }
    (HERE / "batches.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print(f"unsolved            {len(unsolved)}")
    print(f"already transcribed {len(set(unsolved) & covered)}")
    print(f"TO TRANSCRIBE       {len(targets)}")
    print(f"batches             {len(batches)} (max {MAX_BATCH} ads each)")
    sizes = Counter(len(b["records"]) for b in batches)
    print(f"batch sizes         {dict(sorted(sizes.items()))}")
    print()
    top = Counter(b["group"] for b in batches).most_common(12)
    print("largest groups by batch count:")
    for group, count in top:
        total = sum(len(b["records"]) for b in batches if b["group"] == group)
        print(f"   {group:16} {count:3} batches  {total:4} ads")
    for warning in warnings[:10]:
        print(f"warning: {warning}")


if __name__ == "__main__":
    main()
