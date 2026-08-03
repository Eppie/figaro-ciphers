#!/usr/bin/env python3
"""Print one batch's assignment.

Workflow scripts have no filesystem access, so a transcribing agent is given a
batch id and resolves its own work list through this helper.

    python3 corpus/batch.py b007            # the batch's records
    python3 corpus/batch.py b007 --todo     # only records without a pass A yet
    python3 corpus/batch.py b007 --needs-b  # records owed a second pass
    python3 corpus/batch.py --list          # batch ids, groups and sizes

``--needs-b`` reads the pass-A files and applies the rule in notation.py, so
which advertisements get keyed twice never depends on a transcriber correctly
reporting its own glyph counts.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from notation import needs_second_pass


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def load() -> dict:
    path = HERE / "batches.json"
    if not path.is_file():
        raise SystemExit("corpus/batches.json missing; run corpus/plan_batches.py")
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch_id", nargs="?", help="batch id, e.g. b007")
    parser.add_argument("--list", action="store_true", help="list every batch")
    parser.add_argument(
        "--todo",
        action="store_true",
        help="only records that have no pass A file yet",
    )
    parser.add_argument(
        "--pass",
        dest="pass_name",
        default="a",
        choices=["a", "b"],
        help="which pass --todo should test for (default: a)",
    )
    parser.add_argument(
        "--needs-b",
        action="store_true",
        help="records whose pass A earns a second pass and does not have one",
    )
    parser.add_argument(
        "--tsv",
        action="store_true",
        help="bare tab-separated rows with no comment lines, safe to parse",
    )
    args = parser.parse_args()

    payload = load()
    batches = payload["batches"]

    if args.list:
        for batch in batches:
            print(f"{batch['batch_id']}\t{batch['group']}\t{len(batch['records'])}")
        print(f"\n{len(batches)} batches, {payload['targets']} advertisements")
        return

    if not args.batch_id:
        parser.error("give a batch id or --list")

    matches = [b for b in batches if b["batch_id"] == args.batch_id]
    if not matches:
        raise SystemExit(f"unknown batch {args.batch_id!r}")
    batch = matches[0]

    records = batch["records"]
    if args.needs_b:
        owed = []
        for record in records:
            year = record["date"][:4]
            first = HERE / "passes" / year / f"{record['record_id']}.a.json"
            second = HERE / "passes" / year / f"{record['record_id']}.b.json"
            if not first.is_file() or second.is_file():
                continue
            payload = json.loads(first.read_text(encoding="utf-8"))
            if needs_second_pass(str(payload["ciphertext"]), str(payload["grade"])):
                owed.append(record)
        records = owed
    elif args.todo:
        remaining = []
        for record in records:
            year = record["date"][:4]
            existing = HERE / "passes" / year / f"{record['record_id']}.{args.pass_name}.json"
            if not existing.is_file():
                remaining.append(record)
        records = remaining

    if not args.tsv:
        print(
            f"# batch {batch['batch_id']}  group {batch['group']}  "
            f"{len(records)} records"
        )
        print("# write each pass with: python3 corpus/write_pass.py --record ...")
    for record in records:
        print(
            f"{record['record_id']}\t"
            f"archive/{record['image_path']}\t"
            f"{record['size']}\t"
            f"{record['image_sha256']}"
        )


if __name__ == "__main__":
    main()
