import os
FIRST = "3 PM. Empty mug, full memory: refill me, "
SECOND = "or I tell the team what you mutter to your spreadsheet before the first sip."
assert len(FIRST + SECOND) == 117, "entry must stay 117 characters"
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(FIRST + SECOND)
print(FIRST + SECOND)
