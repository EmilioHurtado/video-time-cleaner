"""Utilities for extracting video time ranges from messy notes."""

from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class ParseResult:
    """A cleaned time range and the exact text it came from."""

    cleaned: str
    original: str


# Matches ranges like:
# 3:02.7-3:05.7
# 00:24.3-00:26
# 24.15.10-24:16.80  (common typo: first separator entered as a dot)
_TIME_RANGE_RE = re.compile(
    r"""
    (?<![\w.-])
    (?P<start>\d{1,3}[:.]\d{1,2}(?:\.\d*)?)
    \s*
    (?:-|–|—|to)
    \s*
    (?P<end>\d{1,3}[:.]\d{1,2}(?:\.\d*)?)
    (?![\w.-])
    """,
    re.IGNORECASE | re.VERBOSE,
)


def _clean_time(value: str, *, normalize_dot_separator: bool) -> str:
    value = value.strip().rstrip(",;")

    if normalize_dot_separator and ":" not in value and value.count(".") >= 2:
        first_dot = value.find(".")
        value = value[:first_dot] + ":" + value[first_dot + 1 :]

    if value.endswith("."):
        value += "0"

    return value


def extract_time_ranges(
    text: str,
    *,
    normalize_dot_separator: bool = True,
    dedupe: bool = False,
) -> list[ParseResult]:
    """Extract clean video time ranges from raw pasted notes.

    The function intentionally keeps the user's decimal precision. It only
    normalizes obvious punctuation issues that stop a range from pasting cleanly.
    """

    results: list[ParseResult] = []
    seen: set[str] = set()

    for match in _TIME_RANGE_RE.finditer(text or ""):
        start = _clean_time(
            match.group("start"),
            normalize_dot_separator=normalize_dot_separator,
        )
        end = _clean_time(
            match.group("end"),
            normalize_dot_separator=normalize_dot_separator,
        )
        cleaned = f"{start}-{end}"

        if dedupe and cleaned in seen:
            continue

        seen.add(cleaned)
        results.append(ParseResult(cleaned=cleaned, original=match.group(0)))

    return results


def format_time_ranges(results: list[ParseResult]) -> str:
    """Return one time range per line for spreadsheet pasting."""

    return "\n".join(result.cleaned for result in results)
