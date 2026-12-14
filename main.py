import os

LINE = "Sorry I'm late — the GPS found a shortcut that turned out to be a hill, a goat, and a U-turn."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
