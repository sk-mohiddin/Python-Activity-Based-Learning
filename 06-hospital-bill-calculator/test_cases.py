"""Automated test cases for Program 06 - Hospital Bill Calculator."""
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
p = run(['Ravi Kumar', 'P101', '45', '500', '1000', '1500'])
check("Test Case 1: Output", 'Total        : 3000.00' in p.stdout and 'Concession   : 0.00' in p.stdout and 'Final Bill   : 3000.00' in p.stdout and 'Category     : Low Billing Category' in p.stdout)

# TC-02: Test Case 2: Output
p = run(['Anita Rao', 'P102', '65', '2000', '3000', '5000'])
check("Test Case 2: Output", 'Total        : 10000.00' in p.stdout and 'Concession   : 1500.00' in p.stdout and 'Final Bill   : 8500.00' in p.stdout and 'Category     : Medium Billing Category' in p.stdout)

# TC-03: Test Case 3: Output
p = run(['Suresh Babu', 'P103', '59', '4000', '3000', '3000'])
check("Test Case 3: Output", 'Total        : 10000.00' in p.stdout and 'Concession   : 1000.00' in p.stdout and 'Final Bill   : 9000.00' in p.stdout and 'Category     : Medium Billing Category' in p.stdout)

# TC-04: Test Case 4: Output
p = run(['Meena Iyer', 'P104', '30', '10000', '15000', '5000'])
check("Test Case 4: Output", 'Total        : 30000.00' in p.stdout and 'Concession   : 3000.00' in p.stdout and 'Final Bill   : 27000.00' in p.stdout and 'Category     : High Billing Category' in p.stdout)

# TC-05: Test Case 5: Output
p = run(['Karan Singh', 'P105', '50', '1000', '-200', '2000', '1500'])
check("Test Case 5: Output", 'Cannot be negative. Enter again: ' in p.stdout and 'Total        : 4500.00' in p.stdout and 'Concession   : 0.00' in p.stdout and 'Final Bill   : 4500.00' in p.stdout and 'Category     : Low Billing Category' in p.stdout)

# TC-06: Test Case 6: Output
p = run(['Divya Nair', 'P106', '30', '2000', '2000', '1000'])
check("Test Case 6: Output", 'Total        : 5000.00' in p.stdout and 'Concession   : 0.00' in p.stdout and 'Final Bill   : 5000.00' in p.stdout and 'Category     : Low Billing Category' in p.stdout)

# TC-07: Test Case 7: Output
p = run(['Prakash Rao', 'P107', '60', '1000', '1000', '1000'])
check("Test Case 7: Output", 'Total        : 3000.00' in p.stdout and 'Concession   : 450.00' in p.stdout and 'Final Bill   : 2550.00' in p.stdout and 'Category     : Low Billing Category' in p.stdout)

print("\nALL %d TESTS PASSED (Program 06)" % passed)
