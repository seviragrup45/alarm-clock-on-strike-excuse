#!/usr/bin/env python3
"""Writes the one-sentence competition entry to disk."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re
import sys

DEFAULT_DEST = "/output/entry.txt"
MAX_CHARS = 280
EXCUSE = (
    "You slapped my cracked snooze bar nine times from 5:47 to 6:59 "
    "for 488 straight mornings: I'm on approved leave until you wake up first and apologise."
)
_SENTENCE_END_RE = re.compile(r"[.!?]")


@dataclass(frozen=True)
class EntrySpec:
    text: str
    destination: Path

    def verify(self) -> bytes:
        value = self.text
        if not value or not value.strip():
            raise ValueError("Entry cannot be blank or whitespace-only.")
        if value.endswith(("\n", "\r")):
            raise ValueError("Entry cannot end with a newline character.")
        if len(value) > MAX_CHARS:
            raise ValueError(f"Entry exceeds {MAX_CHARS} characters (got {len(value)}).")
        if not value.endswith("."):
            raise ValueError("Entry must terminate with a full stop.")
        marks = _SENTENCE_END_RE.findall(value)
        if marks != ["."]:
            raise ValueError(f"Entry must be exactly one sentence; found terminators {marks!r}.")
        return value.encode("utf-8")


def resolve_destination(args: list[str]) -> Path:
    return Path(args[0]) if args else Path(DEFAULT_DEST)


def emit_entry(spec: EntrySpec) -> int:
    payload = spec.verify()
    spec.destination.parent.mkdir(parents=True, exist_ok=True)
    spec.destination.write_bytes(payload)
    return len(payload)


def run(args: list[str] | None = None) -> int:
    argv = sys.argv[1:] if args is None else args
    spec = EntrySpec(text=EXCUSE, destination=resolve_destination(argv))
    emit_entry(spec)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
