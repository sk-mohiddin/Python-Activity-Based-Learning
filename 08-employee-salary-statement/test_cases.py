"""Automated test cases for Program 08 - Employee Salary Statement."""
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
p = run(['Asha Reddy', 'E101', '12000', '3000', '5', '100', '1000'])
check("Test Case 1: Output", 'Gross Salary : 16500.00' in p.stdout and 'Income Tax   : 0.00' in p.stdout and 'PF Deduction : 1440.00' in p.stdout and 'Net Salary   : 15060.00' in p.stdout)

# TC-02: Test Case 2: Output
p = run(['Ravi Teja', 'E102', '20000', '5000', '10', '200', '3000'])
check("Test Case 2: Output", 'Gross Salary : 30000.00' in p.stdout and 'Income Tax   : 500.00' in p.stdout and 'PF Deduction : 2400.00' in p.stdout and 'Net Salary   : 27100.00' in p.stdout)

# TC-03: Test Case 3: Output
p = run(['Sana Khan', 'E103', '30000', '10000', '10', '300', '5000'])
check("Test Case 3: Output", 'Gross Salary : 48000.00' in p.stdout and 'Income Tax   : 1800.00' in p.stdout and 'PF Deduction : 3600.00' in p.stdout and 'Net Salary   : 42600.00' in p.stdout)

# TC-04: Test Case 4: Output
p = run(['Mohan Das', 'E104', '50000', '20000', '20', '500', '10000'])
check("Test Case 4: Output", 'Gross Salary : 90000.00' in p.stdout and 'Income Tax   : 7000.00' in p.stdout and 'PF Deduction : 6000.00' in p.stdout and 'Net Salary   : 77000.00' in p.stdout)

# TC-05: Test Case 5: Output
p = run(['Divya Nair', 'E105', '15000', '3000', '0', '150', '2000'])
check("Test Case 5: Output", 'Gross Salary : 20000.00' in p.stdout and 'Income Tax   : 0.00' in p.stdout and 'PF Deduction : 1800.00' in p.stdout and 'Net Salary   : 18200.00' in p.stdout)

# TC-06: Test Case 6: Output
p = run(['Karan Singh', 'E106', '25000', '10000', '10', '100', '4000'])
check("Test Case 6: Output", 'Gross Salary : 40000.00' in p.stdout and 'Income Tax   : 1000.00' in p.stdout and 'PF Deduction : 3000.00' in p.stdout and 'Net Salary   : 36000.00' in p.stdout)

# TC-07: Test Case 7: Output
p = run(['Meena Iyer', 'E107', '40000', '20000', '20', '250', '5000'])
check("Test Case 7: Output", 'Gross Salary : 70000.00' in p.stdout and 'Income Tax   : 4000.00' in p.stdout and 'PF Deduction : 4800.00' in p.stdout and 'Net Salary   : 61200.00' in p.stdout)

print("\nALL %d TESTS PASSED (Program 08)" % passed)
