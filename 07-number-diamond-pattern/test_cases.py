"""Automated test cases for Program 07 - Number Diamond Pattern."""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOL = os.path.join(HERE, "solution.py")

passed = 0


def run(inputs):
    return subprocess.run(
        [sys.executable, SOL],
        input="\n".join(inputs) + "\n",
        capture_output=True, text=True, timeout=15)


def check(label, condition):
    global passed
    assert condition, "FAILED: " + label
    passed += 1
    print("  PASS:", label)

# TC-01: Test 1: Hollow diamond, size 4
p = run(['1', '4'])
check("Test 1: Hollow diamond, size 4", '    2   2' in p.stdout and '  3       3' in p.stdout and '4           4' in p.stdout and '  3       3' in p.stdout and '    2   2' in p.stdout)

# TC-02: Test 2: Filled diamond, size 4
p = run(['2', '4'])
check("Test 2: Filled diamond, size 4", '    1 2 1' in p.stdout and '  1 2 3 2 1' in p.stdout and '1 2 3 4 3 2 1' in p.stdout and '  1 2 3 2 1' in p.stdout and '    1 2 1' in p.stdout)

# TC-03: Test 3: Smallest size (hollow, size 1)
p = run(['1', '1'])
check("Test 3: Smallest size (hollow, size 1)", '1' in p.stdout)

# TC-04: Test 4: Invalid choice and sizes re-prompted
p = run(['3', '1', '0', '51', '3'])
check("Test 4: Invalid choice and sizes re-prompted", 'Enter 1 or 2: ' in p.stdout and 'Size must be 1-50. Enter again: ' in p.stdout and '    1' in p.stdout and '  2   2' in p.stdout and '3       3' in p.stdout and '  2   2' in p.stdout and '    1' in p.stdout)

# TC-05: Test 5: Filled, size 10 (two-digit alignment)
p = run(['2', '10'])
check("Test 5: Filled, size 10 (two-digit alignment)", ' 1  2  3  4  5  6  7  8  9 10  9  8  7  6  5  4  3  2  1' in p.stdout and '                            1' in p.stdout)

# TC-06: Test 6: Non-numeric size (limitation)
p = run(['1', 'abc'])
check("Test 6: Non-numeric size (limitation) -> ValueError", p.returncode != 0 and "ValueError" in p.stderr)

print("\nALL %d TESTS PASSED (Program 07)" % passed)
