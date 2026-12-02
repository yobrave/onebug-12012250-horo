import json
import os
from pathlib import Path


class Entry:
    limit = 159

    def __init__(self, root):
        self.root = Path(root)
        self.text = " ".join((self.root / "entry.txt").read_text(encoding="utf-8").split())

    @property
    def valid(self):
        return 0 < len(self.text) <= self.limit

    def report(self):
        return {"chars": len(self.text), "limit": self.limit, "valid": self.valid, "text": self.text}

    def save(self, folder):
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(self.text + "\n", encoding="utf-8")
        (folder / "verdict.json").write_text(json.dumps(self.report(), indent=2), encoding="utf-8")

    def require_valid(self):
        if not self.valid:
            raise SystemExit(f"horoscope is {len(self.text)} chars, must be 1..{self.limit}")


if __name__ == "__main__":
    entry = Entry(Path(__file__).resolve().parent)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    entry.save(out)
    entry.require_valid()
    print(json.dumps(entry.report()))
