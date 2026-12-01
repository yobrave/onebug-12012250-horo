"""One-line horoscope stager for the programmer horoscope bounty."""
import json
import os

CONFIG = {"file": "entry.txt", "max_chars": 159}


def gather():
    base = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(base, CONFIG["file"]), "r", encoding="utf-8") as fh:
        return fh.read()


def publish(line):
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(outdir, exist_ok=True)
    dest = os.path.join(outdir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line)
    return dest


def run():
    try:
        line = gather().strip()
    except FileNotFoundError:
        raise SystemExit("entry.txt missing next to main.py")
    if not line:
        raise SystemExit("horoscope is empty")
    if len(line) > CONFIG["max_chars"]:
        raise SystemExit("horoscope too long: %d" % len(line))
    publish(line)
    print(json.dumps({"chars": len(line), "words": len(line.split()),
                      "max": CONFIG["max_chars"], "ok": True}))


run()
