"""Automated test cases for Program 03 - Electricity Bill Calculator."""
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

# TC-01: Test Case 1: Output
p = run(['80', '150', '250', '350', '100', '450'])
check("Test Case 1: Output", 'Jan bill: 198.00' in p.stdout and 'Feb bill: 417.50' in p.stdout and 'Mar bill: 837.50' in p.stdout and 'Apr bill: 1467.50' in p.stdout and 'May bill: 240.00' in p.stdout and 'Jun bill: 2202.50' in p.stdout and 'Average bill: 893.83' in p.stdout and 'Mar: unusual increase' in p.stdout and 'Apr: unusual increase' in p.stdout and 'Jun: unusual increase' in p.stdout)

# TC-02: Test Case 2: Output
p = run(['120', '120', '120', '120', '120', '120'])
check("Test Case 2: Output", 'Jan bill: 323.00' in p.stdout and 'Jun bill: 323.00' in p.stdout and 'Average bill: 323.00' in p.stdout)

# TC-03: Test Case 3: Output
p = run(['0', '300', '301', '100', '200', '101'])
check("Test Case 3: Output", 'Jan bill: 30.00' in p.stdout and 'Feb bill: 1100.00' in p.stdout and 'Mar bill: 1107.35' in p.stdout and 'Apr bill: 240.00' in p.stdout and 'May bill: 575.00' in p.stdout and 'Jun bill: 263.15' in p.stdout and 'Average bill: 552.58' in p.stdout and 'Feb: unusual increase' in p.stdout and 'May: unusual increase' in p.stdout)

print("\nALL %d TESTS PASSED (Program 03)" % passed)
