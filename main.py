import os

# Revised: the charger is in sight, which makes the betrayal land faster.
LINE = "At 3%, tell my charger I loved it, tell your 47 tabs they killed me, and goodbye to that unsaved password."

assert len(LINE) <= 140, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
print(len(LINE))
