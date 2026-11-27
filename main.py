import json
import os
import sys
from pathlib import Path

LIMITS = {"floor": 1, "ceiling": 240}
GATE_INPUT = Path(__file__).resolve().parent / "entry.txt"
RULE = "UTF-8 text 1..240 characters, not only white space"


def audit(raw: bytes) -> dict:
    text = raw.decode("utf-8")
    body = text.strip()
    admits = 1 <= len(body) <= LIMITS["ceiling"] and len(body) > 0
    return {"chars": len(body), "body": body, "admits": admits}


def main() -> int:
    report = audit(GATE_INPUT.read_bytes())
    landing = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    landing.mkdir(parents=True, exist_ok=True)
    (landing / "entry.txt").write_bytes(report["body"].encode("utf-8"))
    print(json.dumps({
        "gate": report["admits"],
        "measured": report["chars"],
        "ceiling": LIMITS["ceiling"],
        "rule": RULE,
        "verdict": "admit" if report["admits"] else "reject",
    }))
    return 0 if report["admits"] else 1


if __name__ == "__main__":
    sys.exit(main())
