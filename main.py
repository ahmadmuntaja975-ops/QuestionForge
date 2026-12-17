"""Assemble a reproducible quiz with difficulty quotas and a separate answer key."""
import argparse
import json
from pathlib import Path
import random


def analyze(seed, quota, bank):
    rng = random.Random(seed)
    selected = []
    for level, n in quota.items():
        pool = [row for row in bank if row[0] == level]
        selected.extend(rng.sample(pool, n))
    rng.shuffle(selected)
    return dict(questions=[q for _, q, _ in selected], key=[a for _, _, a in selected])


EXAMPLE = {'seed': 42, 'quota': {'easy': 1, 'hard': 1}, 'bank': [['easy', '2 + 2', '4'], ['hard', 'Binary 1011 in decimal', '11'], ['easy', '5 squared', '25']]}


def self_test():
    output = analyze(**EXAMPLE)
    if not (len(output["questions"]) == 2 and "11" in output["key"]):
        raise AssertionError(output)
    print("Reference case passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, help="Input JSON file")
    parser.add_argument("--test", action="store_true", help="Check reference case")
    parser.add_argument("--example", action="store_true", help="Print example input")
    args = parser.parse_args()
    if args.test:
        return self_test()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8")) if args.file else EXAMPLE
        value = data if args.example else analyze(**data)
        print(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
