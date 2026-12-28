"""Exact-match accuracy per field, plus the list of misses."""
import json
from pathlib import Path

from .classify import classify

DEFAULT_LABELS = Path(__file__).resolve().parent.parent / "data" / "ads.jsonl"
FIELDS = ("required", "optional", "tools", "seniority")


def load(path):
    with open(path, encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def evaluate(ads):
    hits = dict.fromkeys(FIELDS, 0)
    misses = []
    for ad in ads:
        result = classify(ad["text"])
        for name in FIELDS:
            got, expected = getattr(result, name), ad[name]
            if isinstance(expected, list):
                got, expected = sorted(got), sorted(expected)
            if got == expected:
                hits[name] += 1
            else:
                misses.append({"id": ad["id"], "field": name, "expected": expected, "got": got})
    return {"scores": {name: hits[name] / len(ads) for name in FIELDS}, "misses": misses}
