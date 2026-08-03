#!/usr/bin/env python3
"""Shared parsing for the corpus transcription notation.

Tokens, in the order they are recognized:

    <...>     printed plaintext, not part of the cipher
    {a|o}     genuinely ambiguous between the listed candidates
    #         illegible single glyph, position certain
    …         damaged or illegible run, length unknown
    a?        uncertain glyph, ``a`` is the best reading
    a         confident glyph
"""

from __future__ import annotations

import re


GRADES = ("A", "B", "C", "D")
CHARSETS = ("digits", "latin", "mixed", "other")

# Length, not composition, is what predicts an undetected error. Measured over
# the records that have been keyed twice: at twenty cipher glyphs or more the
# two passes disagreed about 40% of the time whether the text was digits, latin
# or mixed; below that, clean short advertisements disagreed about 7% of the
# time. Self-assessed grade does not predict disagreement at all — nearly every
# divergent pair was graded A by both transcribers — so it only ever adds a
# second pass, never withholds one.
DENSE_GLYPHS = 20

TOKEN = re.compile(
    r"""
    <[^<>{}]*>            # literal printed plaintext
  | \{[^{}<>|]+(?:\|[^{}<>|]+)+\}   # alternation, two or more candidates
  | \#                    # illegible single glyph
  | …                     # damaged run
  | [^\s<>{}|#…?]\?       # uncertain glyph (attached: a?)
  | \?                    # confidently printed question mark punctuation
  | [^<>{}|#…?]           # confident glyph
    """,
    re.VERBOSE,
)

UNCERTAIN_MARKS = ("?", "#", "…", "{")


class NotationError(ValueError):
    """Raised when a ciphertext string does not parse."""


def tokenize(text: str) -> list[str]:
    """Split a transcription into tokens, or raise NotationError."""
    tokens: list[str] = []
    position = 0
    while position < len(text):
        match = TOKEN.match(text, position)
        if not match:
            raise NotationError(
                f"unparsable at offset {position}: {text[position:position + 12]!r}"
            )
        tokens.append(match.group())
        position = match.end()
    return tokens


def validate(text: str) -> list[str]:
    """Tokenize and reject structurally broken notation."""
    if text.count("<") != text.count(">"):
        raise NotationError("unbalanced <>")
    if text.count("{") != text.count("}"):
        raise NotationError("unbalanced {}")
    return tokenize(text)


def base_reading(text: str) -> str:
    """Collapse confidence markers to the transcriber's best reading.

    Two passes that produce the same base reading agree about the text and
    differ only in how cautious they were.
    """
    output: list[str] = []
    for token in validate(text):
        if token.startswith("<"):
            output.append(token)
        elif token.startswith("{"):
            output.append(token[1:-1].split("|")[0])
        elif token.endswith("?") and len(token) == 2:
            output.append(token[0])
        else:
            output.append(token)
    return "".join(output)


def uncertainty(text: str) -> int:
    """Count tokens that carry any doubt; used to prefer the cautious pass."""
    return sum(
        1
        for token in validate(text)
        if token.startswith("{")
        or token in {"#", "…"}
        or (len(token) == 2 and token.endswith("?"))
    )


def implied_grade(text: str) -> str:
    """Lowest grade the notation itself justifies (A is clean, C has gaps)."""
    tokens = validate(text)
    if any(token == "…" for token in tokens):
        return "C"
    if any(
        token == "#"
        or token.startswith("{")
        or (len(token) == 2 and token.endswith("?"))
        for token in tokens
    ):
        return "B"
    return "A"


def cipher_glyph_count(text: str) -> int:
    """Alphanumerics outside <literal> spans: how much ciphertext there is."""
    return sum(c.isalnum() for c in re.sub(r"<[^<>]*>", "", text))


def needs_second_pass(text: str, grade: str) -> bool:
    """Whether one pass over this advertisement is enough."""
    if grade != "A":
        return True
    return cipher_glyph_count(text) >= DENSE_GLYPHS


def lint(text: str) -> tuple[list[str], list[str]]:
    """Check a reading against the conventions, returning (errors, warnings).

    Every check here was written from an observed disagreement between two
    independent passes over the same clipping. Convention drift, not eyesight,
    is what most of those disagreements turned out to be.
    """
    errors: list[str] = []
    warnings: list[str] = []

    for span in re.findall(r"<[^<>]*>", text):
        inner = span[1:-1]
        if "¶" in inner:
            errors.append(
                f"{span[:30]}…: ¶ inside a <literal> span. A line break is "
                "structure, not printed words; close the span, place ¶, reopen."
            )
        if not inner.strip():
            errors.append("empty <literal> span")

    # Reading-layer notation belongs in dossiers, never in a transcription.
    for bad, meaning in (("[", "supplied text"), ("(", "corrected glyph")):
        if bad in re.sub(r"<[^<>]*>", "", text):
            warnings.append(
                f"{bad!r} outside a literal span: that is the dossier reading "
                f"convention for {meaning}. Transcriptions use a?, {{a|b}}, # and …"
            )

    stripped = re.sub(r"<[^<>]*>", "", text)
    for first, second, note in (
        ("1", "l", "figure one against lowercase L"),
        ("0", "o", "figure zero against lowercase O"),
        ("0", "O", "figure zero against capital O"),
    ):
        if first in stripped and second in stripped:
            warnings.append(
                f"both {first!r} and {second!r} occur in the ciphertext ({note}). "
                "Confirm each against a known exemplar in this same clipping; "
                "use {" + f"{first}|{second}" + "} where the print cannot settle it."
            )

    if re.search(r"[—–]\s*$", text):
        warnings.append(
            "trailing dash: a rule or em dash closing the advertisement is a "
            "separator between advertisements and is not transcribed."
        )

    return errors, warnings


def charset_of(text: str) -> str:
    """Classify the cipher glyphs, ignoring literal <plaintext> spans."""
    stripped = re.sub(r"<[^<>]*>", "", text)
    glyphs = [c for c in stripped if c.isalnum()]
    if not glyphs:
        return "other"
    digits = sum(c.isdigit() for c in glyphs)
    ratio = digits / len(glyphs)
    if ratio >= 0.9:
        return "digits"
    if ratio <= 0.1:
        return "latin"
    return "mixed"
