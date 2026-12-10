"""The One-Sentence Dev Horror Story entry for make.fun."""
import os

# One sentence, 98 characters, no trailing newline (entry text).
ENTRY = (
    "The production-only bug was mine, according to a commit signed "
    "with my name and dated next Friday."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
