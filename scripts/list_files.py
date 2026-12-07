from pathlib import Path

for path in sorted(Path(".").iterdir(), key=lambda p: p.name.lower()):
    kind = "dir" if path.is_dir() else "file"
    print(kind, repr(path.name))
