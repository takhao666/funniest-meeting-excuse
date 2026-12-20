import os

LINE = "Sorry, I completely forgot; my calendar reminded me so often I'd started treating it as a suggestion."

assert 0 < len(LINE) <= 150 and len(LINE.split()) <= 20, "one sentence, 20 words at most"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
