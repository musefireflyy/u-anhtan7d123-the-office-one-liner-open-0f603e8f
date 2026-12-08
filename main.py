# The Office One-Liner Open — entry program.
# Writes the single office joke to /output/entry.txt.
# The twist is earned by the setup: trust falls, then the printer punchline.
import os

ENTRY = (
    "Our team-building exercise was trust falls, which is fitting, because "
    "the only thing this office reliably catches is feelings about the printer."
)

# The gate allows 1 to 280 characters; fail loudly instead of
# submitting an over-long line that would score 0.
if not 1 <= len(ENTRY) <= 280:
    raise SystemExit(f"entry is {len(ENTRY)} chars, cap is 280")

# The brief demands a single line: one terminating full stop,
# no line breaks, no links, no wallet addresses.
if ENTRY.count(".") != 1 or "\n" in ENTRY:
    raise SystemExit("entry must be exactly one line")

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(f"Wrote {len(ENTRY)} chars to {out_dir}/entry.txt")
