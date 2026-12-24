import os

# One word for the speed, then a note of eight words or fewer.
# The loading bar is not slow, it is in mourning, and it dressed for it.
WORD = "Funeral"
NOTE = "The loading bar is wearing black."

# Normalise whitespace in both parts before joining, so the word count
# below measures the exact text that gets written out.
WORD = " ".join(WORD.split())
NOTE = " ".join(NOTE.split())
LINE = WORD + ". " + NOTE

# Brief limits: note at most eight words, whole entry inside 180 chars.
assert WORD and NOTE, "word and note must not be empty"
assert len(NOTE.split()) <= 8, NOTE
assert LINE, "entry must not be empty"
assert len(LINE) <= 180, len(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    # Exactly one trailing newline, whatever the line ends with.
    f.write(LINE.rstrip() + "\n")
