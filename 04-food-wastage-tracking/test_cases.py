"""Automated test cases for Program 04 - Food Wastage Tracking."""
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

# TC-01: Test 1: Three days, one at the limit
p = run(['3', '10', '100', '95', '200', '170', '150', '135'])
check("Test 1: Three days, one at the limit", 'Leftover: 5, Wastage: 5.00%' in p.stdout and 'Status: Acceptable wastage' in p.stdout and 'Leftover: 30, Wastage: 15.00%' in p.stdout and 'Status: Excessive food wastage!' in p.stdout and 'Leftover: 15, Wastage: 10.00%' in p.stdout and 'Total prepared: 450' in p.stdout and 'Total served: 400' in p.stdout and 'Total leftover: 50' in p.stdout and 'Overall wastage: 11.11%' in p.stdout)

# TC-02: Test 2: No wastage
p = run(['1', '5', '50', '50'])
check("Test 2: No wastage", 'Leftover: 0, Wastage: 0.00%' in p.stdout and 'Status: Acceptable wastage' in p.stdout and 'Total leftover: 0' in p.stdout and 'Overall wastage: 0.00%' in p.stdout)

# TC-03: Test 3: Everything wasted
p = run(['1', '20', '80', '0'])
check("Test 3: Everything wasted", 'Leftover: 80, Wastage: 100.00%' in p.stdout and 'Status: Excessive food wastage!' in p.stdout and 'Overall wastage: 100.00%' in p.stdout)

# TC-04: Test 4: Zero days
p = run(['0', '10'])
check("Test 4: Zero days", 'Total prepared: 0' in p.stdout and 'Total served: 0' in p.stdout and 'Total leftover: 0' in p.stdout)

# TC-05: Test 5: Served more than prepared (limitation)
p = run(['1', '5', '100', '110'])
check("Test 5: Served more than prepared (limitation)", 'Leftover: -10, Wastage: -10.00%' in p.stdout and 'Status: Acceptable wastage' in p.stdout and 'Total leftover: -10' in p.stdout and 'Overall wastage: -10.00%' in p.stdout)

# TC-06: Test 6: Zero meals prepared (limitation)
p = run(['1', '5', '0', '0'])
check("Test 6: Zero meals prepared (limitation) -> ZeroDivisionError", p.returncode != 0 and "ZeroDivisionError" in p.stderr)

print("\nALL %d TESTS PASSED (Program 04)" % passed)
