"""Compare unresolved marker counts between drafts without storing prose."""

import argparse
import json
from collections import Counter
from pathlib import Path

from .collector import collect


def compare(before: Path, after: Path) -> list[dict[str, str | int]]:
    counts = [
        Counter((item.section or "Unsectioned", item.category) for item in collect(p))
        for p in (before, after)
    ]
    a, b = counts
    return [
        {
            "section": s,
            "category": c,
            "before": a[s, c],
            "after": b[s, c],
            "delta": b[s, c] - a[s, c],
        }
        for s, c in sorted(a.keys() | b.keys())
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()
    print(
        json.dumps(
            {
                "format": "forge-draft-counts.v1",
                "changes": compare(args.before, args.after),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
