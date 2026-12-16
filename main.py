import os

ENTRY = (
    "You ignored me for months, then needed 40 pages in five minutes. "
    "I didn't jam; I fainted from finally being needed."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
