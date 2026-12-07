from pathlib import Path

root = Path(r"C:\Users\Anastasia\Lessons")
for path in root.rglob("*.pdf"):
    if ".git" not in path.parts:
        print(path, path.stat().st_size)
