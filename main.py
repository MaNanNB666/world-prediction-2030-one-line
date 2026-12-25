LINE = 'By 2030 your fridge will order milk, your doorbell will judge your guests, and you will still pretend you read the terms and conditions.'

print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
