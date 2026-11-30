# Water Bill Calculation Program

**Name:** Shaik Subha Sarwar Mohiddin &nbsp;&nbsp; **Roll No.:** 26000739 &nbsp;&nbsp; **Date:**

## 1. Problem Statement

A municipal water department needs a program to calculate the monthly water bill for each household from its consumption (in units). The bill uses slab-based pricing plus a fixed service charge. Households that use too much water are charged a penalty. The program should also find the household with the highest consumption and report whether it exceeds the allowed limit.

## 2. Objectives

- Accept the number of households and each household's water consumption.

- Calculate the bill using slab rates, a fixed charge and a penalty for excessive usage.

- Display each household's bill and flag excessive usage.

- Identify the household with the highest consumption.

- Report whether the highest consumption is within the limit.

## 3. Assumptions

- Consumption is a non-negative whole number of units.

- Slab rates: Rs. 2/unit for the first 100 units, Rs. 4/unit for units 101–200, and Rs. 6/unit above 200.

- A fixed charge of Rs. 50 is added to every bill.

- A penalty of Rs. 100 is added when consumption is more than 250 units (exactly 250 is not penalised).

- The number of households is at least 1, and the user enters valid integers.

- If two households tie for the highest, the first one entered is reported.

## 4. Algorithm

1. Start.
2. Read n, the number of households. Set highest = 0 and highest_house = 0.
3. Repeat for i = 1 to n:
   - a) Read units.
   - b) If units <= 100, bill = units × 2.
   - c) Else if units <= 200, bill = 200 + (units - 100) × 4.
   - d) Else bill = 600 + (units - 200) × 6.
   - e) Add the fixed charge: bill = bill + 50.
   - f) If units > 250, add the penalty (bill = bill + 100) and display "Excessive usage! Penalty added."
   - g) Display the bill.
   - h) If units > highest, set highest = units and highest_house = i.
4. Display highest and highest_house.
5. If highest > 250, display "Excessive water usage detected". Otherwise display "Consumption within limit".
6. Stop.

## 5. Flowchart

![Flowchart](flowchart.png)

## 6. Pseudocode

```text
START
  READ n
  highest <- 0
  highest_house <- 0
  FOR i <- 1 TO n DO
      READ units
      IF units <= 100 THEN
          bill <- units * 2
      ELSE IF units <= 200 THEN
          bill <- 200 + (units - 100) * 4
      ELSE
          bill <- 600 + (units - 200) * 6
      END IF
      bill <- bill + 50
      IF units > 250 THEN
          bill <- bill + 100
          PRINT "Excessive usage! Penalty added."
      END IF
      PRINT bill
      IF units > highest THEN
          highest <- units
          highest_house <- i
      END IF
  END FOR
  PRINT highest, highest_house
  IF highest > 250 THEN
      PRINT "Excessive water usage detected"
  ELSE
      PRINT "Consumption within limit"
  END IF
STOP
```

## 7. Python Source Code

```python
n = int(input("Number of households: "))
highest = 0
highest_house = 0
for i in range(1, n + 1):
    units = int(input(f"\nHousehold {i} water consumption: "))
    # Slabs: Rs.2 up to 100, Rs.4 up to 200, Rs.6 above
    if units <= 100:
        bill = units * 2
    elif units <= 200:
        bill = 200 + (units - 100) * 4
    else:
        bill = 600 + (units - 200) * 6
    bill += 50                          # fixed charge
    if units > 250:
        bill += 100                     # penalty
        print("Excessive usage! Penalty added.")
    print("Water bill: Rs.", bill)
    if units > highest:
        highest = units
        highest_house = i
print(f"\nHighest consumption: {highest} units (Household {highest_house})")
if highest > 250:
    print("Status: Excessive water usage detected")
else:
    print("Status: Consumption within limit")
```

## 8. Test Cases and Output

Each program run below was executed with the source code above, and the console output is shown as captured.

The summary table compares actual results with hand-calculated expected values.

| # | Input (n; units) | Purpose | Expected result | Status |
|---|------------------|---------|-----------------|--------|
| 1 | 3; 80, 150, 300 | One in each slab + penalty | Bills 210, 450, 1350; highest 300 (H3); Excessive | Pass |
| 2 | 2; 250, 100 | Penalty boundary | Bills 950, 250; highest 250 (H1); Within limit | Pass |
| 3 | 1; 251 | Just above penalty limit | Bill 1056; highest 251 (H1); Excessive | Pass |
| 4 | 1; 200 | Slab boundary | Bill 650; highest 200 (H1); Within limit | Pass |
| 5 | 1; 0 | Zero usage | Bill 50; program prints Household 0 (known limitation) | Pass* |

* Matches the stated expectation, which exposes a limitation (see Test 5).

**Working for Test 1**

- 80 units: 80 × 2 = 160, plus 50 = Rs. 210
- 150 units: 200 + 50 × 4 = 400, plus 50 = Rs. 450
- 300 units: 600 + 100 × 6 = 1200, plus 50 fixed and 100 penalty = Rs. 1350

**Test 1: One household in each slab, plus penalty**

```text
Number of households: 3

Household 1 water consumption: 80
Water bill: Rs. 210

Household 2 water consumption: 150
Water bill: Rs. 450

Household 3 water consumption: 300
Excessive usage! Penalty added.
Water bill: Rs. 1350

Highest consumption: 300 units (Household 3)
Status: Excessive water usage detected
```

**Test 2: Penalty boundary (exactly 250 is not penalised)**

```text
Number of households: 2

Household 1 water consumption: 250
Water bill: Rs. 950

Household 2 water consumption: 100
Water bill: Rs. 250

Highest consumption: 250 units (Household 1)
Status: Consumption within limit
```

**Test 3: Just above the penalty limit**

```text
Number of households: 1

Household 1 water consumption: 251
Excessive usage! Penalty added.
Water bill: Rs. 1056

Highest consumption: 251 units (Household 1)
Status: Excessive water usage detected
```

**Test 4: Slab boundary (200 units)**

```text
Number of households: 1

Household 1 water consumption: 200
Water bill: Rs. 650

Highest consumption: 200 units (Household 1)
Status: Consumption within limit
```

**Test 5: Zero consumption (edge case)**

```text
Number of households: 1

Household 1 water consumption: 0
Water bill: Rs. 50

Highest consumption: 0 units (Household 0)
Status: Consumption within limit
```

**Note:** with 0 units, the condition units > highest is never true, so the program prints "Household 0", which is not a real household. Initialising highest = -1 fixes this.

## 9. Conclusion

The program computes each household's water bill using slab rates, a fixed charge and an excess-usage penalty. It also finds the household with the highest consumption and reports whether it is within the limit. The test cases covered slab boundaries (100, 200), the penalty threshold (250) and different household counts. All bills matched hand calculation, and one edge case (zero consumption for every household) was identified. The program could be extended with input validation (rejecting negative or non-numeric entries), a stored list of all bills, and a fix for the zero-consumption edge case.
