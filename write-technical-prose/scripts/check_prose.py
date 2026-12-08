#!/usr/bin/env python3
"""Report mechanical review signals in Markdown or plain technical prose."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Sequence


FILLER_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("in order to", re.compile(r"\bin order to\b", re.IGNORECASE)),
    ("it is worth noting", re.compile(r"\bit is worth noting(?: that)?\b", re.IGNORECASE)),
    ("when it comes to", re.compile(r"\bwhen it comes to\b", re.IGNORECASE)),
    ("due to the fact that", re.compile(r"\bdue to the fact that\b", re.IGNORECASE)),
    ("please ensure", re.compile(r"\bplease ensure\b", re.IGNORECASE)),
    ("you will want to", re.compile(r"\byou(?:'|’)ll want to\b|\byou will want to\b", re.IGNORECASE)),
)

HYPE_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("seamlessly", re.compile(r"\bseamlessly\b", re.IGNORECASE)),
    ("effortlessly", re.compile(r"\beffortlessly\b", re.IGNORECASE)),
    ("state-of-the-art", re.compile(r"\bstate-of-the-art\b", re.IGNORECASE)),
    ("blazingly fast", re.compile(r"\bblazingly fast\b", re.IGNORECASE)),
    ("robust", re.compile(r"\brobust\b", re.IGNORECASE)),
    ("powerful", re.compile(r"\bpowerful\b", re.IGNORECASE)),
)

IMPERATIVE_VERBS: frozenset[str] = frozenset(
    {
        "add",
        "apply",
        "build",
        "check",
        "configure",
        "connect",
        "copy",
        "create",
        "delete",
        "download",
        "enable",
        "get",
        "install",
        "open",
        "read",
        "remove",
        "restart",
        "run",
        "scan",
        "select",
        "set",
        "start",
        "stop",
        "update",
        "use",
        "verify",
        "write",
    }
)


@dataclass(frozen=True)
class Finding:
    code: str
    line: int
    text: str
    detail: str


def visible_prose(lines: Sequence[str]) -> list[tuple[int, str]]:
    """Return logical prose blocks with fenced code, HTML, and inline code removed."""
    result: list[tuple[int, str]] = []
    block: list[str] = []
    block_start = 0
    in_fence = False

    def flush() -> None:
        nonlocal block, block_start
        if block:
            result.append((block_start, " ".join(block)))
            block = []
            block_start = 0

    for line_number, raw_line in enumerate(lines, 1):
        stripped = raw_line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            flush()
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if not stripped or stripped.startswith("<"):
            flush()
            continue
        if stripped.startswith("|") or re.fullmatch(r"[-:| ]+", stripped):
            flush()
            continue
        starts_new_block = bool(
            re.match(r"^(?:#{1,6}\s+|[-*+]\s+|\d+[.)]\s+)", stripped)
        )
        if starts_new_block:
            flush()
        without_code = re.sub(r"`[^`]*`", "CODE", raw_line)
        without_links = re.sub(r"\[([^]]+)]\([^)]+\)", r"\1", without_code)
        without_markup = re.sub(r"^[\s>#*+\-\d.)]+", "", without_links).strip()
        if without_markup:
            if not block:
                block_start = line_number
            block.append(without_markup)
    flush()
    return result


def word_count(text: str) -> int:
    return len(re.findall(r"\b[\w'-]+\b", text))


def sentence_fragments(text: str) -> list[str]:
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", text) if part.strip()]


def lint(lines: Sequence[str], maximum_words: int) -> list[Finding]:
    findings: list[Finding] = []
    for line_number, prose in visible_prose(lines):
        for label, pattern in FILLER_PATTERNS:
            if pattern.search(prose):
                findings.append(Finding("FILLER", line_number, prose, f"review phrase: {label}"))
        for label, pattern in HYPE_PATTERNS:
            if pattern.search(prose):
                findings.append(Finding("UNBOUNDED_CLAIM", line_number, prose, f"replace or substantiate: {label}"))
        for sentence in sentence_fragments(prose):
            count = word_count(sentence)
            if count > maximum_words:
                findings.append(
                    Finding(
                        "LONG_SENTENCE",
                        line_number,
                        sentence,
                        f"{count} words; normal-mode review threshold is {maximum_words}",
                    )
                )
            first_word = re.match(r"[A-Za-z]+", sentence)
            condition = re.search(r"\b(if|when|unless)\b", sentence, re.IGNORECASE)
            if (
                first_word
                and first_word.group(0).lower() in IMPERATIVE_VERBS
                and condition
                and condition.start() > 0
            ):
                findings.append(
                    Finding(
                        "TRAILING_CONDITION",
                        line_number,
                        sentence,
                        "review whether the condition must precede the command",
                    )
                )
    return findings


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="UTF-8 input path, or - for standard input")
    parser.add_argument("--max-words", type=int, default=30)
    parser.add_argument("--json", action="store_true")
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    if args.max_words < 1:
        raise ValueError("--max-words must be greater than zero")
    text = sys.stdin.read() if args.path == "-" else Path(args.path).read_text(encoding="utf-8")
    findings = lint(text.splitlines(), args.max_words)
    if args.json:
        print(json.dumps([asdict(finding) for finding in findings], indent=2))
    elif findings:
        for finding in findings:
            print(f"{finding.code} line {finding.line}: {finding.detail}")
            print(f"  {finding.text}")
    else:
        print("no mechanical review signals")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
