"""Automated test cases for Program 10 - Water Bill Calculation."""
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

# TC-01: Test 1: One household in each slab, plus penalty
p = run(['3', '80', '150', '300'])
check("Test 1: One household in each slab, plus penalty", 'Water bill: Rs. 210' in p.stdout and 'Water bill: Rs. 450' in p.stdout and 'Excessive usage! Penalty added.' in p.stdout and 'Water bill: Rs. 1350' in p.stdout and 'Highest consumption: 300 units (Household 3)' in p.stdout and 'Status: Excessive water usage detected' in p.stdout)

# TC-02: Test 2: Penalty boundary (exactly 250 is not penalised)
p = run(['2', '250', '100'])
check("Test 2: Penalty boundary (exactly 250 is not penalised)", 'Water bill: Rs. 950' in p.stdout and 'Water bill: Rs. 250' in p.stdout and 'Highest consumption: 250 units (Household 1)' in p.stdout and 'Status: Consumption within limit' in p.stdout)

# TC-03: Test 3: Just above the penalty limit
p = run(['1', '251'])
check("Test 3: Just above the penalty limit", 'Excessive usage! Penalty added.' in p.stdout and 'Water bill: Rs. 1056' in p.stdout and 'Highest consumption: 251 units (Household 1)' in p.stdout and 'Status: Excessive water usage detected' in p.stdout)

# TC-04: Test 4: Slab boundary (200 units)
p = run(['1', '200'])
check("Test 4: Slab boundary (200 units)", 'Water bill: Rs. 650' in p.stdout and 'Highest consumption: 200 units (Household 1)' in p.stdout and 'Status: Consumption within limit' in p.stdout)

# TC-05: Test 5: Zero consumption (edge case)
p = run(['1', '0'])
check("Test 5: Zero consumption (edge case)", 'Water bill: Rs. 50' in p.stdout and 'Highest consumption: 0 units (Household 0)' in p.stdout and 'Status: Consumption within limit' in p.stdout)

print("\nALL %d TESTS PASSED (Program 10)" % passed)
