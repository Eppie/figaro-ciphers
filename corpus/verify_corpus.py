#!/usr/bin/env python3
"""Validate the transcription corpus.

Checks eligibility, image pinning, notation, and grade/charset consistency.

Every problem is collected and reported together. It deliberately does not
abort on the first bad file: dozens of transcribers run concurrently against
this script, and a hard abort would let one agent's mistake mask, and appear
to be, everyone else's.

    python3 corpus/verify_corpus.py                    # whole corpus
    python3 corpus/verify_corpus.py --record 18870612-MIG
    python3 corpus/verify_corpus.py --mine 1887        # just one year
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

from notation import (
    CHARSETS,
    GRADES,
    NotationError,
    charset_of,
    implied_grade,
    validate,
)


ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
PASSES = HERE / "passes"
OUTPUT = HERE / "transcriptions"

GRADE_ORDER = {grade: index for index, grade in enumerate(GRADES)}
AGREEMENTS = {"exact", "resolved", "contested", "single"}


def load_records() -> dict[str, dict]:
    records: dict[str, dict] = {}
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            record = json.loads(line)
            records[record["record_id"]] = record
    return records


def check_pass(path: Path, records: dict[str, dict], *, rehash: bool) -> list[str]:
    where = path.relative_to(HERE)
    problems: list[str] = []
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        return [f"{where}: invalid JSON ({error})"]

    stem = path.name[: -len(".json")]
    record_id, _, pass_name = stem.rpartition(".")

    if payload.get("record_id") != record_id:
        problems.append(f"{where}: record_id field does not match the file name")
    if pass_name not in {"a", "b", "adj"}:
        problems.append(f"{where}: unknown pass {pass_name!r}")

    record = records.get(record_id)
    if record is None:
        problems.append(f"{where}: not in archive/records.jsonl")
        return problems

    # The project rule: previously solved advertisements are out of scope.
    if record["status"] != "unsolved":
        problems.append(f"{where}: record is source-solved and must not be transcribed")
    if record["date"][:4] != path.parent.name:
        problems.append(f"{where}: should live in passes/{record['date'][:4]}/")

    digest = payload.get("image_sha256", "")
    if digest != record["image_sha256"]:
        problems.append(f"{where}: image_sha256 does not match the manifest")
    elif rehash:
        actual = hashlib.sha256(
            (ROOT / "archive" / record["image_path"]).read_bytes()
        ).hexdigest()
        if actual != digest:
            problems.append(f"{where}: archive image no longer matches its digest")

    grade = payload.get("grade")
    if grade not in GRADES:
        problems.append(f"{where}: bad grade {grade!r}")
    charset = payload.get("charset")
    if charset not in CHARSETS:
        problems.append(f"{where}: bad charset {charset!r}")

    ciphertext = payload.get("ciphertext", "")
    if grade == "D":
        return problems
    if not ciphertext.strip():
        problems.append(f"{where}: empty ciphertext at grade {grade}")
        return problems

    try:
        validate(ciphertext)
    except NotationError as error:
        problems.append(f"{where}: {error}")
        return problems

    floor = implied_grade(ciphertext)
    if grade in GRADE_ORDER and GRADE_ORDER[grade] < GRADE_ORDER[floor]:
        problems.append(
            f"{where}: grade {grade} claims more certainty than the notation "
            f"({floor}) supports"
        )
    expected = charset_of(ciphertext)
    if charset != expected:
        problems.append(
            f"{where}: charset {charset!r} disagrees with the text ({expected!r}); "
            "use corpus/write_pass.py, which computes it"
        )
    return problems


def check_built(records: dict[str, dict]) -> tuple[int, list[str]]:
    problems: list[str] = []
    total = 0
    if not OUTPUT.is_dir():
        return 0, problems
    for path in sorted(OUTPUT.glob("*.tsv")):
        with path.open(encoding="utf-8", newline="") as stream:
            for row in csv.DictReader(stream, delimiter="\t"):
                record_id = row["record_id"]
                record = records.get(record_id)
                total += 1
                if record is None:
                    problems.append(f"{path.name}: unknown record {record_id}")
                    continue
                if record["status"] != "unsolved":
                    problems.append(f"{path.name}: {record_id} is source-solved")
                if row["image_sha256"] != record["image_sha256"]:
                    problems.append(f"{path.name}: {record_id} image hash drifted")
                if row["agreement"] not in AGREEMENTS:
                    problems.append(
                        f"{path.name}: {record_id} bad agreement {row['agreement']!r}"
                    )
    return total, problems


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", help="check only this record id")
    parser.add_argument("--mine", help="check only this year directory")
    parser.add_argument(
        "--no-rehash",
        action="store_true",
        help="skip re-hashing archive images (faster)",
    )
    args = parser.parse_args()

    records = load_records()

    if args.record:
        paths = sorted(PASSES.rglob(f"{args.record}.*.json"))
        if not paths:
            raise SystemExit(f"no pass files for {args.record}")
    elif args.mine:
        paths = sorted((PASSES / args.mine).glob("*.json"))
    else:
        paths = sorted(PASSES.rglob("*.json"))

    problems: list[str] = []
    for path in paths:
        problems.extend(check_pass(path, records, rehash=not args.no_rehash))

    built, built_problems = (0, [])
    if not args.record and not args.mine:
        built, built_problems = check_built(records)
        problems.extend(built_problems)

    if problems:
        print(f"FAILED: {len(problems)} problem(s) across {len(paths)} pass file(s)\n")
        for problem in problems:
            print(f"  {problem}")
        raise SystemExit(1)

    print(f"OK: {len(paths)} pass files; {built} built transcriptions")
    if built:
        counts: Counter[str] = Counter()
        for path in OUTPUT.glob("*.tsv"):
            with path.open(encoding="utf-8", newline="") as stream:
                for row in csv.DictReader(stream, delimiter="\t"):
                    counts[row["agreement"]] += 1
        print(f"    agreement {dict(sorted(counts.items()))}")
    manifest = HERE / "batches.json"
    if manifest.is_file() and built:
        payload = json.loads(manifest.read_text(encoding="utf-8"))
        planned_ids = {
            record["record_id"]
            for batch in payload["batches"]
            for record in batch["records"]
        }
        built_ids = set()
        for path in OUTPUT.glob("*.tsv"):
            with path.open(encoding="utf-8", newline="") as stream:
                built_ids.update(row["record_id"] for row in csv.DictReader(stream, delimiter="\t"))
        active = len(planned_ids & built_ids)
        planned = len(planned_ids)
        print(f"    coverage  {active}/{planned} active targets ({active / planned:.1%})")


if __name__ == "__main__":
    main()
