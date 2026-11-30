"""Automated test cases for Program 02 - Attendance Eligibility Checker."""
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
p = run(['40', '50', '75'])
check("Test Case 1: Output", 'Current Attendance: 80.00%' in p.stdout and 'Status: Eligible' in p.stdout)

# TC-02: Test Case 2: Output
p = run(['30', '50', '75'])
check("Test Case 2: Output", 'Current Attendance: 60.00%' in p.stdout and 'Status: Not Eligible' in p.stdout and '100% attendance: 30 classes' in p.stdout and '90% attendance: 50 classes' in p.stdout and '80% attendance: 150 classes' in p.stdout)

# TC-03: Test Case 3: Output
p = run(['32', '50', '75'])
check("Test Case 3: Output", 'Current Attendance: 64.00%' in p.stdout and '100% attendance: 22 classes' in p.stdout and '90% attendance: 37 classes' in p.stdout and '80% attendance: 110 classes' in p.stdout)

# TC-04: Test Case 4: Output
p = run(['30', '40', '75'])
check("Test Case 4: Output", 'Current Attendance: 75.00%' in p.stdout and 'Status: Eligible' in p.stdout)

# TC-05: Test Case 5: Output
p = run(['20', '30', '80'])
check("Test Case 5: Output", 'Current Attendance: 66.67%' in p.stdout and '100% attendance: 20 classes' in p.stdout and '90% attendance: 40 classes' in p.stdout and '80% attendance: Cannot reach threshold' in p.stdout)

# TC-06: Test Case 6: Output
p = run(['40', '50', '90'])
check("Test Case 6: Output", 'Current Attendance: 80.00%' in p.stdout and '100% attendance: 50 classes' in p.stdout and '90% attendance: Cannot reach threshold' in p.stdout and '80% attendance: Cannot reach threshold' in p.stdout)

# TC-07: Test Case 7: Output
p = run(['60', '50', '75', '30', '50', '120', '30', '50', '75'])
check("Test Case 7: Output", 'Invalid input. Enter again.' in p.stdout and 'Invalid input. Enter again.' in p.stdout and 'Current Attendance: 60.00%' in p.stdout and '100% attendance: 30 classes' in p.stdout and '90% attendance: 50 classes' in p.stdout and '80% attendance: 150 classes' in p.stdout)

# TC-08: Test Case 8: Output
p = run(['49', '50', '100'])
check("Test Case 8: Output", 'Current Attendance: 98.00%' in p.stdout and '100% attendance: Cannot reach threshold' in p.stdout and '90% attendance: Cannot reach threshold' in p.stdout and '80% attendance: Cannot reach threshold' in p.stdout)

print("\nALL %d TESTS PASSED (Program 02)" % passed)
