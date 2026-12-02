import json
import os
from pathlib import Path


class HoroscopeStager:
    keys = ("ok", "chars", "words", "where")

    def __init__(self, root):
        self.root = Path(root)

    def source(self):
        return self.root / "entry.txt"

    ceiling = 159

    def run(self):
        raw = self.source().read_text(encoding="utf-8").strip()
        line = " ".join(raw.split())
        if len(line) > self.ceiling:
            raise SystemExit("entry over ceiling")
        info = {
            "ok": bool(line),
            "chars": len(line),
            "words": len(line.split()),
            "where": self.source().name,
            "ceiling": self.ceiling,
        }
        return info


def main():
    base = Path(__file__).resolve().parent
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    target.mkdir(parents=True, exist_ok=True)
    stager = HoroscopeStager(base)
    info = stager.run()
    if not info["ok"]:
        raise SystemExit("empty entry")
    (target / "entry.txt").write_bytes(
        (stager.source().read_text(encoding="utf-8").strip() + "\n").encode("utf-8")
    )
    print(json.dumps(info))


if __name__ == "__main__":
    main()
