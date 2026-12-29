"""Run from any directory with Python 3.9+ and the standard library."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
def run(loader, source, target):
    result = subprocess.run([sys.executable, str(ROOT / loader), str(source), str(target)],
                            capture_output=True, text=True, check=True, timeout=10)
    observed = json.loads(result.stdout)
    if observed != json.loads(target.read_text(encoding="utf-8")):
        raise RuntimeError("Printed state differs from written state")
    return observed

def main():
    print("Python", sys.version.split()[0])
    expected = {"checkpoint":"quarry", "schema":2, "lives":3}
    ok = True
    for loader in ["control.py", "patched.py"]:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            native = run(loader, ROOT / "native.json", tmp / "native-out.json")
            first = run(loader, ROOT / "legacy.json", tmp / "migrated.json")
            second = run(loader, tmp / "migrated.json", tmp / "second.json")
            for label, state in [("native",native),("migrate",first),("restart",second)]:
                print(loader, label, state["checkpoint"], state["lives"],
                      "PASS" if state == expected else "FAIL")
                wanted = dict(expected)
                if loader == "control.py" and label != "native":
                    wanted["checkpoint"] = "market"
                ok = ok and state == wanted
    print("Expected pattern reproduced" if ok else "Unexpected output: inspect the files")
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
