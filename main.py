LINE = "By 2030, your car will drive itself, your fridge will shop itself, and you'll still lose your phone while holding it."

assert 0 < len(LINE) < 140, len(LINE)
print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
