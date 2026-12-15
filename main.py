import os

ENTRY = "I'm not late because of traffic. I'm late because I sat in my car for ten minutes rehearsing how to walk in like I wasn't late."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
