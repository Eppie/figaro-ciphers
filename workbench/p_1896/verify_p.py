#!/usr/bin/env python3
"""Verify the safe P-family boundary and rejected exact-edition screen."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
START = "1896-06-24"
END = "1896-07-29"
QUARANTINED = "18960725-P"
DIAGNOSTIC_ABSENCES = (
    "acaro", "guto", "adito", "cosio", "guro", "corno", "oideto",
    "adivo", "cobro", "colmo",
)
CESGES = ROOT / "workbench/v/reference/cesges-de-damis-1889/cihm_00889-layout.txt"


def main() -> None:
    records = []
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as handle:
        for line in handle:
            record = json.loads(line)
            if record["identifier"] == "P" and START <= record["date"] <= END:
                records.append(record)
    assert len(records) == 19
    by_id = {record["record_id"]: record for record in records}
    assert by_id[QUARANTINED]["solution_or_note"] != ""

    digest_rows = []
    for line in (HERE / "source-sha256.txt").read_text(encoding="utf-8").splitlines():
        digest, relative = line.split(maxsplit=1)
        digest_rows.append((digest, relative))
    assert len(digest_rows) == 18
    assert QUARANTINED not in "\n".join(relative for _, relative in digest_rows)

    for digest, relative in digest_rows:
        source = (HERE / relative).resolve()
        record_id = source.stem
        record = by_id[record_id]
        assert record["status"] == "unsolved"
        assert record["cipher_details"] == ""
        assert record["solution_or_note"] == ""
        assert hashlib.sha256(source.read_bytes()).hexdigest() == digest

    candidate = CESGES.read_text(encoding="utf-8", errors="ignore")
    for token in DIAGNOSTIC_ABSENCES:
        assert not re.search(rf"(?i)(?<![a-z]){token}(?![a-z])", candidate), token
    print("18 eligible P images verified; 1 source-noted clipping quarantined")
    print("Boucherville 1889 fails the diagnostic exact-codeword screen")


if __name__ == "__main__":
    main()
