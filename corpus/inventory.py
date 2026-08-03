#!/usr/bin/env python3
"""Build a reproducible inventory of every source-unsolved advertisement.

The detailed TSV keeps source status separate from local transcription state.
The Markdown summary is intended for humans deciding which batches to assign
next.  Run this only after ``plan_batches.py`` so batch ids are current.
"""

from __future__ import annotations

import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import plan_batches


ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
PASSES = HERE / "passes"
DETAIL = HERE / "inventory.tsv"
SUMMARY = HERE / "INVENTORY.md"

FIELDS = [
    "record_id",
    "date",
    "identifier",
    "image_path",
    "category",
    "batch_id",
    "pass_a",
    "pass_b",
    "adjudication",
    "grade_a",
    "charset_a",
    "cipher_glyphs_a",
    "image_sha256",
]


def load_passes(pass_name: str) -> dict[str, dict[str, object]]:
    found = {}
    for path in sorted(PASSES.glob(f"*/*.{pass_name}.json")):
        payload = json.loads(path.read_text(encoding="utf-8"))
        found[str(payload["record_id"])] = payload
    return found


def cipher_glyph_count(text: str) -> int:
    without_literals = re.sub(r"<[^<>]*>", "", text)
    return sum(character.isalnum() for character in without_literals)


def batch_map() -> tuple[dict[str, str], int]:
    payload = json.loads((HERE / "batches.json").read_text(encoding="utf-8"))
    mapping = {
        record["record_id"]: batch["batch_id"]
        for batch in payload["batches"]
        for record in batch["records"]
    }
    return mapping, len(payload["batches"])


def markdown_table(headers: list[str], rows: list[list[object]]) -> list[str]:
    output = [
        "| " + " | ".join(headers) + " |",
        "|" + "|".join("---" for _ in headers) + "|",
    ]
    output.extend("| " + " | ".join(map(str, row)) + " |" for row in rows)
    return output


def main() -> None:
    records = plan_batches.load_records()
    covered, warnings = plan_batches.transcribed_ids(records)
    unsolved = {
        record_id: record
        for record_id, record in records.items()
        if record["status"] == "unsolved"
    }
    targets = set(unsolved) - covered
    batches, batch_count = batch_map()
    pass_a = load_passes("a")
    pass_b = load_passes("b")
    adjudications = load_passes("adj")
    rows = []
    for record_id, record in sorted(
        unsolved.items(), key=lambda item: (item[1]["date"], item[0])
    ):
        first = pass_a.get(record_id)
        if record_id in covered:
            category = "workbench_transcribed"
        elif first:
            category = "corpus_pass_a"
        else:
            category = "pending_pass_a"
        text = str(first.get("ciphertext", "")) if first else ""
        rows.append(
            {
                "record_id": record_id,
                "date": record["date"],
                "identifier": record["identifier"],
                "image_path": "archive/" + record["image_path"],
                "category": category,
                "batch_id": batches.get(record_id, "") if record_id in targets else "",
                "pass_a": "yes" if first else "no",
                "pass_b": "yes" if record_id in pass_b else "no",
                "adjudication": "yes" if record_id in adjudications else "no",
                "grade_a": first.get("grade", "") if first else "",
                "charset_a": first.get("charset", "") if first else "",
                "cipher_glyphs_a": cipher_glyph_count(text) if first else "",
                "image_sha256": record["image_sha256"],
            }
        )

    with DETAIL.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    categories = Counter(row["category"] for row in rows)
    target_a = set(targets) & set(pass_a)
    pending_a = set(targets) - set(pass_a)
    redundant_a = (set(unsolved) & covered) & set(pass_a)

    required_b = set()
    for record_id in target_a:
        first = pass_a[record_id]
        glyphs = cipher_glyph_count(str(first["ciphertext"]))
        if first["grade"] != "A" or (
            glyphs >= 20 and first["charset"] in {"digits", "mixed"}
        ):
            required_b.add(record_id)

    by_year: dict[str, Counter[str]] = defaultdict(Counter)
    for row in rows:
        year = str(row["date"])[:4]
        by_year[year]["source"] += 1
        by_year[year][str(row["category"])] += 1

    pending_labels = Counter(
        unsolved[record_id]["identifier"] or "[unlabelled]"
        for record_id in pending_a
    )
    batches_pending = Counter(
        batches[record_id] for record_id in pending_a if record_id in batches
    )

    lines = [
        "# Source-unsolved transcription inventory",
        "",
        "Generated from `archive/records.jsonl`, workbench transcription evidence,",
        "`corpus/batches.json`, and the per-record pass files. Regenerate with:",
        "",
        "```console",
        "python3 corpus/plan_batches.py",
        "python3 corpus/inventory.py",
        "```",
        "",
        "`source-unsolved` is the archive's initial status. It therefore includes",
        "advertisements that workbench dossiers have since solved but that the",
        "source database still lists as unsolved.",
        "",
        "## Current totals",
        "",
    ]
    lines += markdown_table(
        ["Measure", "Advertisements"],
        [
            ["All archive records", len(records)],
            ["Source-unsolved records", len(unsolved)],
            ["Already transcribed completely in workbench dossiers", len(set(unsolved) & covered)],
            ["Assigned to the standalone transcription corpus", len(targets)],
            ["Corpus targets with pass A", len(target_a)],
            ["Corpus targets still awaiting pass A", len(pending_a)],
            ["Pass-A records redundant with workbench coverage", len(redundant_a)],
            ["High-priority independent pass B required", len(required_b)],
            ["High-priority pass B still outstanding", len(required_b - set(pass_b))],
        ],
    )
    lines += [
        "",
        f"The queue is partitioned into **{batch_count} non-overlapping batches**;",
        f"**{len(batches_pending)} batches** still contain at least one pass-A target.",
        "The complete record-level inventory is in [`inventory.tsv`](inventory.tsv).",
        "",
        "## By year",
        "",
    ]
    lines += markdown_table(
        ["Year", "Source-unsolved", "Workbench-covered", "Corpus pass A", "Pending pass A"],
        [
            [
                year,
                counts["source"],
                counts["workbench_transcribed"],
                counts["corpus_pass_a"],
                counts["pending_pass_a"],
            ]
            for year, counts in sorted(by_year.items())
        ],
    )
    lines += ["", "## Largest pending labels", ""]
    lines += markdown_table(
        ["Printed label", "Pending pass A"],
        [[label, count] for label, count in pending_labels.most_common(30)],
    )
    lines += [
        "",
        "## State definitions",
        "",
        "- `workbench_transcribed`: a dossier already contains a complete, image-checked ciphertext.",
        "- `corpus_pass_a`: eligible standalone target with an initial diplomatic transcription.",
        "- `pending_pass_a`: eligible standalone target with no initial transcription yet.",
        "- Pass B is mandatory after any doubtful pass A and for digit/mixed ciphertexts of at least 20 glyphs; clean short ads are sampled separately.",
        "- Agents write only disjoint per-record pass files. Shared TSVs and this inventory are rebuilt centrally.",
    ]
    if warnings:
        lines += ["", "## Planner warnings", ""]
        lines += [f"- {warning}" for warning in warnings]

    SUMMARY.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"wrote {DETAIL.relative_to(ROOT)} ({len(rows)} records)")
    print(f"wrote {SUMMARY.relative_to(ROOT)}")
    print(f"targets: {len(targets)}; pass A: {len(target_a)}; pending A: {len(pending_a)}")


if __name__ == "__main__":
    main()
