from pathlib import Path

candidates = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Users\Anastasia\AppData\Local\Google\Chrome\Application\chrome.exe",
]
for candidate in candidates:
    path = Path(candidate)
    print(path.exists(), candidate)
