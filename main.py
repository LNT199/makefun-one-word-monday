from pathlib import Path

WORD = "Rerun"

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(WORD, encoding="utf-8")
print(WORD)
