"""Automated test cases for Program 01 - Appliance Energy Consumption."""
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

# TC-01: Test 1: Two appliances, one week
p = run(['2', 'Fan', '2', '2', '2', '2', '2', '2', '2', 'AC', '5', '6', '5', '4', '7', '6', '5', '8', '30'])
check("Test 1: Two appliances, one week", 'Fan [2.0, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0]' in p.stdout and 'AC [5.0, 6.0, 5.0, 4.0, 7.0, 6.0, 5.0]' in p.stdout and 'Fan Weekly total: 14.0 units' in p.stdout and 'AC Weekly total: 38.0 units <- Exceeds weekly limit!' in p.stdout and 'Day 5 Total: 9.0 units <- Daily limit exceeded!' in p.stdout and 'Day 2 Total: 8.0 units' in p.stdout and 'Day 6 Total: 8.0 units' in p.stdout)

# TC-02: Test 2: Totals exactly equal to the limits
p = run(['1', 'Heater', '3', '3', '3', '3', '3', '3', '3', '3', '21'])
check("Test 2: Totals exactly equal to the limits", 'Heater Weekly total: 21.0 units' in p.stdout and 'Day 1 Total: 3.0 units' in p.stdout and 'Day 7 Total: 3.0 units' in p.stdout)

# TC-03: Test 3: Mixed flags, one appliance
p = run(['1', 'Oven', '4', '0', '6', '0', '5', '0', '7', '5', '20'])
check("Test 3: Mixed flags, one appliance", 'Oven Weekly total: 22.0 units <- Exceeds weekly limit!' in p.stdout and 'Day 3 Total: 6.0 units <- Daily limit exceeded!' in p.stdout and 'Day 7 Total: 7.0 units <- Daily limit exceeded!' in p.stdout and 'Day 5 Total: 5.0 units' in p.stdout)

# TC-04: Test 4: Decimal units
p = run(['2', 'TV', '1.5', '2.5', '0.5', '1', '1.5', '2', '3', 'Laptop', '0.1', '0.2', '0.3', '0.1', '0.2', '0.3', '0.1', '3', '10'])
check("Test 4: Decimal units", 'TV Weekly total: 12.0 units <- Exceeds weekly limit!' in p.stdout and 'Laptop Weekly total: 1.3 units' in p.stdout and 'Day 7 Total: 3.1 units <- Daily limit exceeded!' in p.stdout and 'Day 1 Total: 1.6 units' in p.stdout)

# TC-05: Test 5: Zero appliances
p = run(['0', '10', '50'])
check("Test 5: Zero appliances", '--- WEEKLY CONSUMPTION MATRIX ---' in p.stdout and '--- APPLIANCE TOTALS ---' in p.stdout and '--- DAILY TOTALS ---' in p.stdout)

# TC-06: Test 6: Non-numeric units (limitation)
p = run(['1', 'Fan', 'abc'])
check("Test 6: Non-numeric units (limitation) -> ValueError", p.returncode != 0 and "ValueError" in p.stderr)

print("\nALL %d TESTS PASSED (Program 01)" % passed)
