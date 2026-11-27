"""Run every check and print one line each:   python check.py"""
import sys

import checks

failed = 0
print(f"{'CHECK':34} RESULT  WHY")
for name, ok, why in checks.run():
    failed += not ok
    print(f"{name:34} {'PASS' if ok else 'FAIL'}    {why}")
print(f"\n{failed} failed" if failed else "\nall checks pass")
sys.exit(1 if failed else 0)
