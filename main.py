import os

LINE = (
    "I didn't jam five minutes before your deadline — "
    "I saw 'final_v9' and paused to grieve the other eight."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
