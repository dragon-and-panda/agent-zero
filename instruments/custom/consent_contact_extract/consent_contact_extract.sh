#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -lt 1 ] || [ "$#" -gt 2 ]; then
  echo "usage: $0 <input.csv> [output.csv]"
  exit 64
fi

input_path="$1"
output_path="${2:-consented_contacts.csv}"

python3 - "$input_path" "$output_path" <<'PY'
import csv
import pathlib
import sys

POSITIVE = {"1", "true", "yes", "y", "opt_in", "opt-in", "consented", "allowed", "subscribed"}
EMAIL_KEYS = ["email", "email_address", "contact_email"]
CONSENT_KEYS = ["consent", "opt_in", "opt-in", "marketing_consent", "email_opt_in", "subscribed", "permission"]

input_path = pathlib.Path(sys.argv[1])
output_path = pathlib.Path(sys.argv[2])

if not input_path.exists():
    raise SystemExit(f"input file not found: {input_path}")

with input_path.open(newline="", encoding="utf-8-sig") as handle:
    reader = csv.DictReader(handle)
    if reader.fieldnames is None:
        raise SystemExit("csv has no header row")

    field_map = {name.strip().lower(): name for name in reader.fieldnames}
    email_key = next((field_map[key] for key in EMAIL_KEYS if key in field_map), None)
    consent_key = next((field_map[key] for key in CONSENT_KEYS if key in field_map), None)

    if not email_key:
        raise SystemExit("missing email column")
    if not consent_key:
        raise SystemExit("missing consent column")

    rows = []
    seen = set()
    processed = 0

    for row_number, row in enumerate(reader, start=2):
        processed += 1
        email = (row.get(email_key) or "").strip().lower()
        consent = (row.get(consent_key) or "").strip().lower()
        if not email or "@" not in email:
            continue
        if consent not in POSITIVE:
            continue
        if email in seen:
            continue
        seen.add(email)
        rows.append(
            {
                "email": email,
                "consent_source_column": consent_key,
                "source_row": str(row_number),
            }
        )

with output_path.open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=["email", "consent_source_column", "source_row"])
    writer.writeheader()
    writer.writerows(rows)

print(f"processed_rows={processed}")
print(f"consented_contacts={len(rows)}")
print(f"output={output_path}")
PY
