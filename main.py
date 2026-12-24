import os

# One word for the speed, then a note of eight words or fewer.
# The loading bar is not slow, it is in mourning, and it dressed for it.
WORD = "Funeral"
NOTE = "The loading bar is wearing black."
LINE = WORD + ". " + NOTE

# Brief limits: note at most eight words, whole entry inside 180 chars.
assert len(NOTE.split()) <= 8, NOTE
assert len(LINE) <= 180, len(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
