"""make.fun competition entry u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.

Writes the entry line to MAKEFUN_OUTPUT_DIR/entry.txt and self-verifies
the output bytes match ENTRY_LINE + " exactly. Run with:
  MAKEFUN_OUTPUT_DIR=/path python3 main.py
"""

import os

ENTRY_LINE = "One star. Three packets this week and you still treat my flavor packet like a garnish for your midnight existential crisis. The mug agrees."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

output_path = os.path.join(output_dir, "entry.txt")
with open(output_path, "w") as f:
    f.write(ENTRY_LINE + "\n")

# Self-check: verify written content exactly matches ENTRY_LINE + "\n"
with open(output_path, "r") as f:
    written = f.read()
if written != ENTRY_LINE + "\n":
    raise ValueError(
        f"Written content mismatch! Expected {len(ENTRY_LINE)+1} bytes, got {len(written)} bytes"
    )

# Read back and verify byte count
with open(output_path, "rb") as f:
    data = f.read()
expected_len = len(ENTRY_LINE) + 1  # +1 for trailing newline
if len(data) != expected_len:
    raise ValueError(f"Byte count mismatch: expected {expected_len}, got {len(data)}")

print(f"Entry written successfully to {output_path} ({len(data)} bytes)")