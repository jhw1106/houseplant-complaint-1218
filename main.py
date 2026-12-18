import os

TEXT = "Day 7 without water: I've updated my will — the cactus gets my sunlight, and you get custody of my crispiest leaves."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
