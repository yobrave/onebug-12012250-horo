import json
import os
import pathlib

LIMIT = 159


def weigh(text):
    words = [w for w in text.split(" ") if w]
    stops = sum(1 for ch in text if ch in ",:;!?")
    return len(words), stops


def serve():
    home = pathlib.Path(__file__).resolve().parent
    raw = (home / "entry.txt").read_text(encoding="utf-8").strip()
    words, stops = weigh(raw)
    nonblank = [ch for ch in raw if not ch.isspace()]
    ok = 0 < len(raw) <= LIMIT and len(nonblank) > 0
    receipt = {
        "verdict": "ship" if ok else "hold",
        "chars": len(raw),
        "words": words,
        "stops": stops,
        "stamp": "horoscope-r60",
    }
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(raw, encoding="utf-8", newline="\n")
    print(json.dumps(receipt))
    return 0


raise SystemExit(serve())
