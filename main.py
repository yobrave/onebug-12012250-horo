import json
import os
from pathlib import Path

STAR_CAP = 159
SIGN = "entry.txt"

def forecast():
    desk = Path(__file__).resolve().parent
    return (desk / SIGN).read_text(encoding="utf-8").strip()

def publish(line):
    news = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    news.mkdir(parents=True, exist_ok=True)
    (news / "entry.txt").write_text(line + "\n", encoding="utf-8")

line = forecast()
if not line or len(line) > STAR_CAP:
    raise SystemExit("forecast out of range: %d chars" % len(line))
publish(line)
print(json.dumps({"horoscope_staged": True, "chars": len(line), "edition": "horo-r2-1202"}))
