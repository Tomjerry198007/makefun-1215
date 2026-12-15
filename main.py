# Honest-excuse entry: one candid line, written to the output file.
import os

OPENING = "I missed the deadline because I spent Tuesday making it perfect, "
CLOSING = (
    "Wednesday undoing perfection, and Thursday discovering the simple "
    "version was right all along."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(OPENING + CLOSING)
