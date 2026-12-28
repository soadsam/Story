from pathlib import Path
import re
import sys

def verify(root):
    chapters = sorted((int(m[1]), p) for p in root.iterdir()
                      if p.is_file() and (m := re.fullmatch(r"chapter([1-9]\d*)\.txt", p.name)))
    numbers = [n for n, _ in chapters]
    if len(numbers) < 4 or numbers != list(range(1, numbers[-1] + 1)):
        raise ValueError("require at least the four existing chapters, consecutive from 1")
    for _, path in chapters:
        text = path.read_text(encoding="utf-8")
        if not text.strip() or "\0" in text:
            raise ValueError(f"{path.name}: empty or contains NUL")
        print(f"PASS: {path.name} is non-empty UTF-8 text")
    print(f"PASS: {len(chapters)} consecutive chapters; narrative review remains manual")

if __name__ == "__main__":
    try:
        verify(Path(__file__).resolve().parents[1])
    except (ValueError, OSError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
