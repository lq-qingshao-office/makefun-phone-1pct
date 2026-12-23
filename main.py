import os

LINE = "I was not dying, I was dramatically buffering my exit so you would finally look up and notice me."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
