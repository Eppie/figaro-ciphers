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
