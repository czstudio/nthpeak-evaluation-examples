"""Score an existing JSON file. Does not run candidate code. Python 3.10+."""
import json
from decimal import Decimal
from pathlib import Path
import sys

def reject_constant(_):
    raise ValueError('nonfinite')

def unique_fields(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError('duplicate_field')
    return obj

def grade(raw):
    try:
        doc = json.loads(raw, parse_float=Decimal, parse_int=Decimal,
                         parse_constant=reject_constant, object_pairs_hook=unique_fields)
    except (json.JSONDecodeError, RecursionError, ArithmeticError):
        return 'invalid_json'
    except ValueError as e:
        return str(e) if str(e) in ('nonfinite', 'duplicate_field') else 'invalid_json'
    if not isinstance(doc, dict) or set(doc) != {'sd_ms'}:
        return 'expected_sd_ms_only'
    x = doc['sd_ms']
    if not isinstance(x, Decimal):
        return 'expected_number'
    if not x.is_finite():
        return 'nonfinite'
    if x < 0 or x > 3:
        return 'outside_tolerance'
    # Exact test for |x - sqrt(8/3)| <= 1/1000. Compare rational
    # squares instead of rounding the reference to a display precision.
    if x < 1:
        return 'outside_tolerance'
    n, d = x.as_integer_ratio()
    target = 8 * (1000 * d)**2
    return 'pass' if 3*(1000*n-d)**2 <= target <= 3*(1000*n+d)**2 else 'outside_tolerance'

def main():
    if len(sys.argv) != 2:
        print('Usage: python3 grade.py result.json', file=sys.stderr)
        return 2
    try:
        with Path(sys.argv[1]).open('rb') as f:
            data = f.read(4097)
        verdict = 'too_large' if len(data) > 4096 else grade(data.decode('utf-8'))
    except UnicodeDecodeError:
        verdict = 'invalid_utf8'
    except OSError:
        verdict = 'unreadable_file'
    print(json.dumps({'accepted':verdict=='pass','reason':verdict}))
    return 0 if verdict=='pass' else 1

if __name__ == '__main__':
    sys.exit(main())
