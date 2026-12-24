import os
line = "I guarded your snacks; 2 a.m. you had the master key."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
