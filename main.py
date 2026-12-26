import os

TEXT = "In 2030, your fridge orders the milk itself, then charges you $2.99 a month for the premium shelf it sits on."

assert 1 <= len(TEXT) <= 180, len(TEXT)

out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
with open(out, "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT), TEXT)
