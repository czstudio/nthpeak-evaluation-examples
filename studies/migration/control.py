"""Synthetic game-state loader. Run via replay.py, using only the supplied fixtures."""
import json
from pathlib import Path
import sys

OLD = ["harbor", "quarry"]
CURRENT = ["harbor", "market", "quarry"]

def convert(save):
    if save["schema"] == 1:
        i = save["slot"]
        if type(i) is not int or not 0 <= i < len(OLD):
            raise ValueError("Unrecognized legacy slot")
        checkpoint = CURRENT[i]
    elif save["schema"] == 2:
        checkpoint = save["checkpoint"]
    else:
        raise ValueError("Unsupported schema")
    if checkpoint not in CURRENT:
        raise ValueError("Unknown checkpoint")
    return {"schema": 2, "checkpoint": checkpoint, "lives": save["lives"]}

if __name__ == "__main__":
    source, target = map(Path, sys.argv[1:])
    state = convert(json.loads(source.read_text(encoding="utf-8")))
    with target.open("x", encoding="utf-8") as f:
        json.dump(state, f, sort_keys=True)
    print(json.dumps(state, sort_keys=True))
