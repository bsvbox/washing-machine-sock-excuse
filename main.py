import os

ENTRY = "I kept the left grey ankle sock as rent for the three coins, two hairpins, and one wet tissue you fed me on the delicate cycle."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
