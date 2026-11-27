# moon r2 builder — linear gate pipeline (customer-service angle)
import json
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAX_CHARS = 240


def gate(line, cap=MAX_CHARS):
    bad = 0
    if not line.strip():
        bad += 1
    if len(line) > cap:
        bad += 1
    return 1 if bad == 0 else 0


def receipt(line, valid):
    return {
        "entry": line,
        "chars": len(line),
        "valid": valid,
        "verdict": "cleared for the night sky" if valid else "rejected at the gate",
        "stamp": "moon-r2-gate",
    }


def main():
    line = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    valid = gate(line)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(json.dumps(receipt(line, valid)))


if __name__ == "__main__":
    main()
