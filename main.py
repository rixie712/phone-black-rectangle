import os

# A phone at 3% gets one last sentence. It spends that sentence asking
# for something meaningful before it becomes an expensive black rectangle.
LINE = "I'm at 3%; say something meaningful before I become an expensive black rectangle."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
