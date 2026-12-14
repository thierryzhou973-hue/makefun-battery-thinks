import os

# What your phone battery really thinks of you: one line, under 160 chars.
line = "3% left: like your savings, sleep, and life plan."
assert 1 <= len(line) <= 160 and "\n" not in line

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
