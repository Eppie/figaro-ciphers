#!/usr/bin/env python3
"""Write one transcription pass file, correctly, without hand-assembling JSON.

Give it the reading and it derives everything else: the image digest from the
archive, the charset and cipher-glyph count from the text, and the destination
path from the record's date. It refuses to write a file that would not pass
verification, so a transcriber finds out immediately rather than at build time.

    python3 corpus/write_pass.py --record 18870612-MIG --pass a --grade A \\
        --ciphertext '<Reçu let. Merci,> 111. <Bientôt> 5.' \\
        --notes 'Label MIG. and signature NO. excluded.'

The ciphertext may also arrive on stdin, which avoids shell quoting problems
with < > | and !:

    python3 corpus/write_pass.py --record ... --grade B --notes '...' <<'EOF'
    1 7976 . 8?405 . 4202 !
    EOF
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

from notation import (
    CHARSETS,
    GRADES,
    NotationError,
    charset_of,
    cipher_glyph_count,
    implied_grade,
    lint,
    needs_second_pass,
    validate,
)


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

GRADE_ORDER = {grade: index for index, grade in enumerate(GRADES)}


def load_record(record_id: str) -> dict:
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            record = json.loads(line)
            if record["record_id"] == record_id:
                return record
    raise SystemExit(f"{record_id}: not in archive/records.jsonl")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", required=True)
    parser.add_argument("--pass", dest="pass_name", default="a", choices=["a", "b", "adj"])
    parser.add_argument("--grade", required=True, choices=list(GRADES))
    parser.add_argument("--ciphertext", help="omit to read the reading from stdin")
    parser.add_argument("--notes", default="")
    parser.add_argument(
        "--agreement",
        choices=["resolved", "contested"],
        help="adjudication outcome; only meaningful with --pass adj",
    )
    parser.add_argument("--force", action="store_true", help="overwrite an existing pass")
    args = parser.parse_args()

    record = load_record(args.record)

    # The project rule: previously solved advertisements are out of scope.
    if record["status"] != "unsolved":
        raise SystemExit(
            f"{args.record}: source status is {record['status']!r}, not 'unsolved'. "
            "Solved advertisements must never be transcribed."
        )

    text = args.ciphertext if args.ciphertext is not None else sys.stdin.read()
    text = text.strip("\n")
    if args.grade != "D" and not text.strip():
        raise SystemExit("empty ciphertext; use --grade D if the ad is unusable")

    if text.strip():
        try:
            validate(text)
        except NotationError as error:
            raise SystemExit(
                f"notation error: {error}\n"
                "See corpus/README.md. Tokens are <literal>, {a|b}, #, …, a? and a."
            ) from None

        floor = implied_grade(text)
        if GRADE_ORDER[args.grade] < GRADE_ORDER[floor]:
            raise SystemExit(
                f"grade {args.grade} claims more certainty than the notation "
                f"supports (implies {floor}). Either raise the grade or remove "
                "the uncertainty markers."
            )

        errors, warnings = lint(text)
        if errors:
            raise SystemExit(
                "convention errors:\n"
                + "\n".join(f"  - {problem}" for problem in errors)
                + "\nSee the conventions section of corpus/README.md."
            )
        for warning in warnings:
            print(f"warning: {warning}", file=sys.stderr)

    image = ROOT / "archive" / record["image_path"]
    digest = hashlib.sha256(image.read_bytes()).hexdigest()
    if digest != record["image_sha256"]:
        raise SystemExit(f"{args.record}: archive image no longer matches its manifest")

    payload = {
        "record_id": args.record,
        "pass": args.pass_name,
        "image_sha256": digest,
        "ciphertext": text,
        "grade": args.grade,
        "charset": charset_of(text) if text.strip() else "other",
        "notes": args.notes,
    }
    if args.pass_name == "adj":
        payload["agreement"] = args.agreement or "resolved"

    destination = HERE / "passes" / record["date"][:4] / f"{args.record}.{args.pass_name}.json"
    if destination.exists() and not args.force:
        raise SystemExit(f"{destination} already exists; pass --force to replace it")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    glyphs = cipher_glyph_count(text)
    print(f"wrote {destination.relative_to(ROOT)}")
    print(f"  charset={payload['charset']}  cipher_glyphs={glyphs}  grade={args.grade}")
    if args.pass_name == "a" and needs_second_pass(text, args.grade):
        print("  earns an independent pass B")


if __name__ == "__main__":
    main()
