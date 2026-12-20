import os

LINE = "Sorry, I completely forgot; my calendar reminded me so often I'd started treating it as a suggestion."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
