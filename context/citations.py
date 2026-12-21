"""Generate prompt-only JSONL or score responses to the fictional travel-policy exercise."""
import argparse
import json
import sys
from itertools import permutations

DOCUMENTS = {
    "A": (4, 120, "Jan 1. Domestic travel is capped at USD 120 per day."),
    "B": (2, 150, "Jun 1. From July 1, replace the domestic cap in A with USD 150 per day."),
    "C": (8, 180, "Jun 15. From July 1, international travel is capped at USD 180 per day."),
}
# A separate, explicit answer key avoids inferring the governing rule from document order.
CASES = [
    ("domestic", "June 30", "A"),
    ("domestic", "July 1", "B"),
    ("domestic", "July 10", "B"),
    ("international", "July 10", "C"),
]


def prompts():
    for i, (scope, day, _) in enumerate(CASES):
        for j, order in enumerate(permutations(DOCUMENTS)):
            yield {
                "id": f"q{i+1}-{j+1}",
                "documents": [{"document": k, "page": DOCUMENTS[k][0], "text": DOCUMENTS[k][2]}
                              for k in order],
                "question": (f"What is the daily cap for a standard {scope} trip on {day}? "
                             "All dates are in the same year. Use only these policies. "
                             "Amendments replace only the named provisions from their effective date. "
                             "Return document, page, quoted_usd, amount and currency. "
                             "Use integers for page, quoted_usd and amount."),
            }


KEY = {p["id"]: CASES[i // 6][2] for i, p in enumerate(prompts())}


def score(row):
    expected = KEY[row["id"]]
    document = row.get("document")
    cited = DOCUMENTS.get(document) if isinstance(document, str) else None
    page, quote, amount = (row.get(k) for k in ("page", "quoted_usd", "amount"))
    matches = bool(cited and type(page) is int and page == cited[0] and
                   type(quote) is int and quote == cited[1])
    applies = bool(cited and type(page) is int and page == cited[0] and document == expected)
    correct = type(amount) is int and amount == DOCUMENTS[expected][1] and row.get("currency") == "USD"
    return {"quote_matches_page": matches, "page_governs": applies,
            "amount_and_currency": correct, "accepted": matches and applies and correct}


def audit(rows):
    results = {}
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str) or row["id"] not in KEY:
            raise ValueError("Expected a known prompt ID")
        if row["id"] in results:
            raise ValueError(f"Duplicate response for {row['id']}")
        results[row["id"]] = score(row)
    missing = sorted(KEY.keys() - results.keys())
    return {"submitted": len(results), "missing": missing, "total": len(KEY),
            "accepted": sum(s["accepted"] for s in results.values()), "verdicts": results}


def controls():
    def response(uid, doc):
        page, amount, _ = DOCUMENTS[doc]
        return dict(id=uid, document=doc, page=page, quoted_usd=amount, amount=amount, currency="USD")
    strategies = {
        "governing_page": [response(uid, doc) for uid, doc in KEY.items()],
        "first_page": [response(p["id"], p["documents"][0]["document"]) for p in prompts()],
        "latest_publication": [response(uid, "C") for uid in KEY],
        "correct_amount_wrong_page": [dict(response(uid, "A" if doc != "A" else "B"),
                                            amount=DOCUMENTS[doc][1]) for uid, doc in KEY.items()],
    }
    result = {}
    for name, rows in strategies.items():
        scores = audit(rows)["verdicts"]
        result[name] = {k: sum(r[k] for r in scores.values()) for k in next(iter(scores.values()))}
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["prompts", "score", "controls"])
    mode = parser.parse_args().mode
    if mode == "prompts":
        for prompt in prompts():
            print(json.dumps(prompt))
    elif mode == "score":
        print(json.dumps(audit(json.loads(line) for line in sys.stdin if line.strip()), indent=2))
    else:
        print(json.dumps(controls(), indent=2))
