#!/usr/bin/env python3
"""Merge per-pass transcription JSON into year-sharded TSVs.

Agents write one file per record per pass, so parallel batches never contend
for the same file. This step is the only writer of ``transcriptions/``.
"""

from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

from notation import base_reading, uncertainty


ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
PASSES = HERE / "passes"
OUTPUT = HERE / "transcriptions"

COLUMNS = [
    "record_id",
    "date",
    "identifier",
    "ciphertext",
    "grade",
    "agreement",
    "charset",
    "n_groups",
    "notes",
    "image_sha256",
]


def load_records() -> dict[str, dict]:
    records: dict[str, dict] = {}
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            record = json.loads(line)
            records[record["record_id"]] = record
    return records


def collect() -> dict[str, dict[str, dict]]:
    """passes/<year>/<record_id>.<pass>.json -> {record_id: {pass: payload}}"""
    found: dict[str, dict[str, dict]] = defaultdict(dict)
    for path in sorted(PASSES.rglob("*.json")):
        stem = path.name[: -len(".json")]
        record_id, _, pass_name = stem.rpartition(".")
        if not record_id:
            raise SystemExit(f"cannot parse pass file name: {path}")
        found[record_id][pass_name] = json.loads(path.read_text(encoding="utf-8"))
    return found


def resolve(record_id: str, passes: dict[str, dict]) -> dict:
    """Decide the canonical reading and the agreement level for one record."""
    adjudication = passes.get("adj")
    first, second = passes.get("a"), passes.get("b")

    if first is None and adjudication is None:
        raise SystemExit(f"{record_id}: no pass A and no adjudication")

    if second is None:
        chosen = adjudication or first
        return {**chosen, "agreement": "single"}

    if first["ciphertext"] == second["ciphertext"]:
        return {**first, "agreement": "exact"}

    if base_reading(first["ciphertext"]) == base_reading(second["ciphertext"]):
        # Same reading, different caution. Keep the more conservative pass.
        cautious = max((first, second), key=lambda p: uncertainty(p["ciphertext"]))
        return {**cautious, "agreement": "exact"}

    if adjudication is None:
        # Substantive disagreement still awaiting an adjudicator.
        cautious = max((first, second), key=lambda p: uncertainty(p["ciphertext"]))
        return {**cautious, "agreement": "contested"}

    settled = adjudication.get("agreement", "resolved")
    return {**adjudication, "agreement": settled}


def main() -> None:
    records = load_records()
    found = collect()
    if not found:
        print("no passes yet; nothing to build")
        return

    rows_by_year: dict[str, list[dict]] = defaultdict(list)
    for record_id, passes in sorted(found.items()):
        if record_id not in records:
            raise SystemExit(f"{record_id}: not in archive/records.jsonl")
        record = records[record_id]
        merged = resolve(record_id, passes)
        ciphertext = merged["ciphertext"]
        rows_by_year[record["date"][:4]].append(
            {
                "record_id": record_id,
                "date": record["date"],
                "identifier": record["identifier"],
                "ciphertext": ciphertext,
                "grade": merged["grade"],
                "agreement": merged["agreement"],
                "charset": merged["charset"],
                "n_groups": len(ciphertext.split()),
                "notes": merged.get("notes", ""),
                "image_sha256": record["image_sha256"],
            }
        )

    OUTPUT.mkdir(exist_ok=True)
    for year, rows in sorted(rows_by_year.items()):
        rows.sort(key=lambda r: (r["date"], r["record_id"]))
        path = OUTPUT / f"{year}.tsv"
        with path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(
                stream, fieldnames=COLUMNS, delimiter="\t", lineterminator="\n"
            )
            writer.writeheader()
            writer.writerows(rows)

    total = sum(len(rows) for rows in rows_by_year.values())
    agreement = Counter(r["agreement"] for rows in rows_by_year.values() for r in rows)
    grades = Counter(r["grade"] for rows in rows_by_year.values() for r in rows)
    print(f"built {total} transcriptions across {len(rows_by_year)} year files")
    print(f"  agreement {dict(sorted(agreement.items()))}")
    print(f"  grades    {dict(sorted(grades.items()))}")
    contested = [
        r["record_id"]
        for rows in rows_by_year.values()
        for r in rows
        if r["agreement"] == "contested"
    ]
    if contested:
        print(f"  awaiting adjudication: {len(contested)}")
        for record_id in contested[:10]:
            print(f"    {record_id}")


if __name__ == "__main__":
    main()
