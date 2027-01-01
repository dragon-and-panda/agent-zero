#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

EMAIL_PATTERN = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE)
ALLOWED_PURPOSES = {"crm_hygiene", "customer_migration", "support_followup", "dedupe"}
TEXT_SUFFIXES = {".txt", ".md", ".csv", ".json", ".eml", ".mbox", ".log"}
MAX_FILE_BYTES = 2 * 1024 * 1024


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extract contact emails from authorized first-party files."
    )
    parser.add_argument("--authorization", required=True)
    parser.add_argument("--purpose", required=True)
    parser.add_argument("--input", dest="inputs", action="append", required=True)
    parser.add_argument("--output", required=True)
    return parser.parse_args()


def ensure_allowed(authorization: str, purpose: str) -> None:
    if authorization.strip().lower() != "owner_authorized":
        raise SystemExit("Authorization must be 'owner_authorized'.")
    purpose = purpose.strip().lower()
    if purpose not in ALLOWED_PURPOSES:
        allowed = ", ".join(sorted(ALLOWED_PURPOSES))
        raise SystemExit(f"Purpose must be one of: {allowed}")


def iter_files(raw_inputs: list[str]) -> list[Path]:
    files: list[Path] = []
    for raw_input in raw_inputs:
        path = Path(raw_input)
        if path.is_dir():
            for child in sorted(path.rglob("*")):
                if child.is_file():
                    files.append(child)
        elif path.is_file():
            files.append(path)
    return files


def extract_rows(paths: list[Path]) -> list[tuple[str, str]]:
    rows: list[tuple[str, str]] = []
    seen: set[tuple[str, str]] = set()

    for path in paths:
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if path.stat().st_size > MAX_FILE_BYTES:
            continue

        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue

        for email in sorted(set(EMAIL_PATTERN.findall(text))):
            key = (email.lower(), str(path))
            if key in seen:
                continue
            seen.add(key)
            rows.append((str(path), email))

    return rows


def write_csv(output_path: Path, rows: list[tuple[str, str]]) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["source_file", "email"])
        writer.writerows(rows)


def main() -> None:
    args = parse_args()
    ensure_allowed(args.authorization, args.purpose)
    files = iter_files(args.inputs)
    rows = extract_rows(files)
    write_csv(Path(args.output), rows)
    print(f"Wrote {len(rows)} rows to {args.output}")


if __name__ == "__main__":
    main()
