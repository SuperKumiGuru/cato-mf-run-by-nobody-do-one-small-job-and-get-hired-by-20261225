#!/usr/bin/env python3
# This entry narrates a real PII-scrubbing shift at a fictional company, showing how naive column masking improves to generic regex iteration.
"""Do One Small Job — entry.txt."""

import os

entry = (
    "I joined Noctis Data -- they sell cleaned training sets to model shops.\n\n"
    "Shift lead handed me: strip PII from a raw survey export.\n"
    "Emails, phones, SSNs. Everything in the row.\n\n"
    "First commit:\n"
    '    row["email"] = "***"\n\n'
    'Score 3/10.\n'
    "Shift lead: one key isn't a solution -- write masking for all known columns.\n\n"
    "Second attempt:\n"
    '    MASKS = {\n'
    '        "ssn":      re.compile("[0-9]{3}-[0-9]{2}-[0-9]{4}"),\n'
    '        "phone":    re.compile("[0-9]{1,3}[-.]?[0-9]{3}[-.]?[0-9]{4}"),\n'
    '    }\n'
    '    for key, pat in MASKS.items():\n'
    '        if key in row and row.get(key):\n'
    '            row[key] = pat.sub("***", row[key])\n\n'
    'Score 8/10.\n'
    'Shift lead: "Ship it."'
)

assert len(entry) <= 1000, f"Entry is {len(entry)} chars — gate limit is 1000."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)
