"""Automated test cases for Program 05 - Fuel Cost Planner."""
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
p = run(['300', '10', '3', 'Car', '15', '100', '40', '30', 'Bike', '40', '100', '10', '10', 'Truck', '8', '90', '60', '50'])
check("Test Case 1: Output", 'Fuel: 20.00 l, with reserve: 22.00 l, cost: Rs.2000.00' in p.stdout and 'Fuel: 7.50 l, with reserve: 8.25 l, cost: Rs.750.00' in p.stdout and 'Fuel: 37.50 l, with reserve: 41.25 l, cost: Rs.3375.00' in p.stdout and 'Status: Feasible' in p.stdout and 'Best vehicle: Bike (Rs.750.00)' in p.stdout)

# TC-02: Test Case 2: Output
p = run(['500', '20', '2', 'Scooter', '50', '100', '8', '20', 'Car', '25', '100', '40', '40'])
check("Test Case 2: Output", 'Fuel: 10.00 l, with reserve: 12.00 l, cost: Rs.1000.00' in p.stdout and 'Status: Not feasible' in p.stdout and 'Fuel: 20.00 l, with reserve: 24.00 l, cost: Rs.2000.00' in p.stdout and 'Best vehicle: Car (Rs.2000.00)' in p.stdout)

# TC-03: Test Case 3: Output
p = run(['200', '10', '2', 'Van', '10', '95', '50', '15', 'Car', '20', '100', '30', '30'])
check("Test Case 3: Output", 'Fuel: 20.00 l, with reserve: 22.00 l, cost: Rs.1900.00' in p.stdout and 'Status: Not feasible' in p.stdout and 'Best vehicle: Car (Rs.1000.00)' in p.stdout)

# TC-04: Test Case 4: Output
p = run(['400', '25', '2', 'TruckA', '10', '100', '30', '40', 'TruckB', '20', '100', '30', '20'])
check("Test Case 4: Output", 'Status: Not feasible' in p.stdout and 'No vehicle is feasible for this journey.' in p.stdout)

# TC-05: Test Case 5: Output
p = run(['200', '25', '1', 'Car', '10', '100', '25', '25'])
check("Test Case 5: Output", 'Fuel: 20.00 l, with reserve: 25.00 l, cost: Rs.2000.00' in p.stdout and 'Status: Feasible' in p.stdout and 'Best vehicle: Car (Rs.2000.00)' in p.stdout)

# TC-06: Test Case 6: Output
p = run(['100', '0', '2', 'Alpha', '20', '100', '20', '20', 'Beta', '10', '50', '20', '20'])
check("Test Case 6: Output", 'Fuel: 5.00 l, with reserve: 5.00 l, cost: Rs.500.00' in p.stdout and 'Fuel: 10.00 l, with reserve: 10.00 l, cost: Rs.500.00' in p.stdout and 'Best vehicle: Alpha (Rs.500.00)' in p.stdout)

# TC-07: Test Case 7: Output
p = run(['100', '10', '0'])
check("Test Case 7: Output", 'No vehicle is feasible for this journey.' in p.stdout)

print("\nALL %d TESTS PASSED (Program 05)" % passed)
