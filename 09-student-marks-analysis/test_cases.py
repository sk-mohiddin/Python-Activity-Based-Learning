"""Automated test cases for Program 09 - Student Marks Analysis."""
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

# TC-01: Test 1: Three students, three subjects
p = run(['3', '3', '80', '70', '90', '60', '50', '40', '90', '95', '85', '75'])
check("Test 1: Three students, three subjects", '[80, 70, 90]' in p.stdout and '[60, 50, 40]' in p.stdout and '[90, 95, 85]' in p.stdout and 'Student 1  Total: 240  Average: 80.00' in p.stdout and 'Student 2  Total: 150  Average: 50.00' in p.stdout and 'Student 3  Total: 270  Average: 90.00' in p.stdout and 'Top Performer: Student 3 (Average: 90.00)' in p.stdout and 'Subject 1 Average: 76.67' in p.stdout and 'Subject 2 Average: 71.67 <- Low Performance Subject!' in p.stdout and 'Subject 3 Average: 71.67 <- Low Performance Subject!' in p.stdout)

# TC-02: Test 2: Tie for top performer
p = run(['2', '2', '80', '60', '70', '70', '70'])
check("Test 2: Tie for top performer", 'Student 1  Total: 140  Average: 70.00' in p.stdout and 'Student 2  Total: 140  Average: 70.00' in p.stdout and 'Top Performer: Student 1 (Average: 70.00)' in p.stdout and 'Subject 1 Average: 75.00' in p.stdout and 'Subject 2 Average: 65.00 <- Low Performance Subject!' in p.stdout)

# TC-03: Test 3: One student, one subject
p = run(['1', '1', '55', '60'])
check("Test 3: One student, one subject", 'Student 1  Total: 55  Average: 55.00' in p.stdout and 'Top Performer: Student 1 (Average: 55.00)' in p.stdout and 'Subject 1 Average: 55.00 <- Low Performance Subject!' in p.stdout)

# TC-04: Test 4: Subject average equal to the limit
p = run(['2', '2', '60', '80', '60', '80', '60'])
check("Test 4: Subject average equal to the limit", 'Subject 1 Average: 60.00' in p.stdout and 'Subject 2 Average: 80.00' in p.stdout and 'Top Performer: Student 1 (Average: 70.00)' in p.stdout)

# TC-05: Test 5: Zero students (limitation)
p = run(['0', '3'])
check("Test 5: Zero students (limitation) -> ValueError", p.returncode != 0 and "ValueError" in p.stderr)

# TC-06: Test 6: Zero subjects (limitation)
p = run(['2', '0'])
check("Test 6: Zero subjects (limitation) -> ZeroDivisionError", p.returncode != 0 and "ZeroDivisionError" in p.stderr)

print("\nALL %d TESTS PASSED (Program 09)" % passed)
