"""python -m nl_job_radar classify AD.txt... | eval [LABELS.jsonl]"""
import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from .classify import classify
from .evaluate import DEFAULT_LABELS, evaluate, load


def main(argv=None):
    parser = argparse.ArgumentParser(prog="nl_job_radar", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    c = sub.add_parser("classify", help="read one or more ad text files")
    c.add_argument("files", nargs="+", type=Path)
    c.add_argument("--speak", default="", help="languages you work in, comma separated")
    e = sub.add_parser("eval", help="score the classifier against labelled ads")
    e.add_argument("labels", nargs="?", type=Path, default=DEFAULT_LABELS)
    e.add_argument("--min", type=float, default=0.0, help="fail below this accuracy")
    args = parser.parse_args(argv)

    if args.command == "classify":
        mine = {s.strip().lower() for s in args.speak.split(",") if s.strip()}
        for path in args.files:
            found = asdict(classify(path.read_text(encoding="utf-8")))
            if mine:
                found["missing"] = sorted(set(found["required"]) - mine)
            print(json.dumps({"file": path.name, **found}, ensure_ascii=False))
        return 0

    report = evaluate(load(args.labels))
    for name, score in report["scores"].items():
        print(f"{name:10} {score:.0%}")
    for miss in report["misses"]:
        print(f"  miss {miss['id']} {miss['field']}: expected {miss['expected']}, got {miss['got']}")
    return 1 if min(report["scores"].values()) < args.min else 0


if __name__ == "__main__":
    sys.exit(main())
