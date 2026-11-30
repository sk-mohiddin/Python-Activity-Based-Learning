# Appliance Energy Consumption Program

**Name:** Shaik Subha Sarwar Mohiddin &nbsp;&nbsp; **Roll No.:** 26000739 &nbsp;&nbsp; **Date:**

## 1. Problem Statement

A household wants to monitor how much electricity its appliances use. The program reads the number of appliances, then the name of each appliance and the units it consumed on each of the 7 days of a week, and stores them as a matrix (one row per appliance, one column per day). It then reads a daily consumption limit and a weekly limit per appliance. It must display the matrix, the weekly total of each appliance, and the total of all appliances for each day, and flag every appliance whose weekly total exceeds the weekly limit and every day whose total exceeds the daily limit.

## 2. Objectives

- Read the appliance names and their daily units for 7 days into a matrix using nested loops.

- Read the daily consumption limit and the weekly appliance limit.

- Display the weekly consumption matrix (appliance name with its 7 values).

- Calculate each appliance's weekly total (row sum) and flag it if it exceeds the weekly limit.

- Calculate each day's total across all appliances (column sum) and flag it if it exceeds the daily limit.

## 3. Assumptions

- The week has exactly 7 days, and the number of appliances is a whole number. Zero appliances is allowed and produces empty sections (Test 5).

- Units are entered as numbers, and decimals are allowed. A non-numeric value stops the program (Test 6), and negative values are not rejected.

- The limits are read after all the data, and may be decimals. A total is flagged only when it is strictly greater than the limit.

- Totals are printed exactly as Python calculates them, without rounding. On some older Python versions, decimal sums can show tiny floating-point errors (for example 1.3000000000000003).

## 4. Algorithm

1. Start.
2. Read n, the number of appliances. Create empty lists names and matrix.
3. For each appliance i: read its name, then read the units for days 1 to 7 into a list row. Append the name to names and row to matrix.
4. Read daily_limit and weekly_limit.
5. Display each appliance name followed by its row (the weekly consumption matrix).
6. For each appliance, calculate total = sum of its row and display it. If total > weekly_limit, also display "Exceeds weekly limit!".
7. For each day d (each column of the matrix), calculate total = sum of the column and display it. If total > daily_limit, also display "Daily limit exceeded!".
8. Stop.

## 5. Flowchart

![Flowchart](flowchart.png)

## 6. Pseudocode

```text
START
  READ n
  names <- empty list
  matrix <- empty list
  FOR i <- 1 TO n DO
      READ name
      row <- empty list
      FOR d <- 1 TO 7 DO
          READ units
          append units to row
      END FOR
      append name to names
      append row to matrix
  END FOR
  READ daily_limit
  READ weekly_limit
  PRINT "WEEKLY CONSUMPTION MATRIX"
  FOR EACH (name, row) IN (names, matrix) DO
      PRINT name, row
  END FOR
  PRINT "APPLIANCE TOTALS"
  FOR EACH (name, row) IN (names, matrix) DO
      total <- SUM(row)
      PRINT name, total
      IF total > weekly_limit THEN
          PRINT "Exceeds weekly limit!"
      END IF
  END FOR
  PRINT "DAILY TOTALS"
  FOR d <- 1 TO 7 DO
      total <- SUM(column d of matrix)
      PRINT d, total
      IF total > daily_limit THEN
          PRINT "Daily limit exceeded!"
      END IF
  END FOR
STOP
```

## 7. Python Source Code

```python
n = int(input("Number of appliances: "))
names = []
matrix = []
for i in range(n):
    names.append(input("\nAppliance name: "))
    matrix.append([float(input(f"Units for day {d}: ")) for d in range(1, 8)])
daily_limit = float(input("\nDaily consumption limit: "))
weekly_limit = float(input("Weekly appliance limit: "))
print("\n--- WEEKLY CONSUMPTION MATRIX ---")
for name, row in zip(names, matrix):
    print(name, row)
print("\n--- APPLIANCE TOTALS ---")
for name, row in zip(names, matrix):
    total = sum(row)
    print(f"{name} Weekly total: {total} units", "<- Exceeds weekly limit!" if total > weekly_limit else "")
print("\n--- DAILY TOTALS ---")
for d, column in enumerate(zip(*matrix), 1):
    total = sum(column)
    print(f"Day {d} Total: {total} units", "<- Daily limit exceeded!" if total > daily_limit else "")
```

## 8. Test Cases and Output

Each run below was executed with the source code above, and the console output is shown as captured.

For Tests 1 to 5 the printed matrix, weekly totals, daily totals and flags were also checked automatically against an independent calculation using exact decimal arithmetic, and all matched.

| # | Input | Expected result | Status |
|---|-------|-----------------|--------|
| 1 | 2 appliances; Fan 2 each day; AC 5 6 5 4 7 6 5; daily limit 8; weekly limit 30 | Weekly totals: Fan 14, AC 38 (only AC flagged); daily totals 7, 8, 7, 6, 9, 8, 7 (only day 5 flagged) | Pass |
| 2 | 1 appliance; Heater 3 each day; daily limit 3; weekly limit 21 | Weekly total 21 and every daily total 3 equal the limits, so nothing is flagged | Pass |
| 3 | 1 appliance; Oven 4 0 6 0 5 0 7; daily limit 5; weekly limit 20 | Weekly total 22 flagged; day 3 (6) and day 7 (7) flagged; day 5 (5) is not | Pass |
| 4 | 2 appliances; TV 1.5 2.5 0.5 1 1.5 2 3; Laptop 0.1 0.2 0.3 0.1 0.2 0.3 0.1; limits 3 and 10 | TV total 12.0 flagged (above 10); Laptop total 1.3; day 7 total 3.1 flagged (above 3) | Pass |
| 5 | 0 appliances; daily limit 10; weekly limit 50 | No error: the three headings are printed with nothing under them | Pass |
| 6 | 1 appliance; Fan; day 1 units: abc | Program stops with ValueError | Pass* |

* Behaves as expected for the code as written, which shows a limitation (see the note under Test 6).

**Working for Test 1**

- Fan: 7 x 2 = 14. AC: 5 + 6 + 5 + 4 + 7 + 6 + 5 = 38. Only AC is above the weekly limit of 30.
- Daily totals (Fan + AC): 7, 8, 7, 6, 9, 8, 7. With a daily limit of 8, only day 5 (9) is above it. Days 2 and 6 equal the limit, so they are not flagged.

**Test 1: Two appliances, one week**

```text
Number of appliances: 2

Appliance name: Fan
Units for day 1: 2
Units for day 2: 2
Units for day 3: 2
Units for day 4: 2
Units for day 5: 2
Units for day 6: 2
Units for day 7: 2

Appliance name: AC
Units for day 1: 5
Units for day 2: 6
Units for day 3: 5
Units for day 4: 4
Units for day 5: 7
Units for day 6: 6
Units for day 7: 5

Daily consumption limit: 8
Weekly appliance limit: 30

--- WEEKLY CONSUMPTION MATRIX ---
Fan [2.0, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0]
AC [5.0, 6.0, 5.0, 4.0, 7.0, 6.0, 5.0]

--- APPLIANCE TOTALS ---
Fan Weekly total: 14.0 units 
AC Weekly total: 38.0 units <- Exceeds weekly limit!

--- DAILY TOTALS ---
Day 1 Total: 7.0 units 
Day 2 Total: 8.0 units 
Day 3 Total: 7.0 units 
Day 4 Total: 6.0 units 
Day 5 Total: 9.0 units <- Daily limit exceeded!
Day 6 Total: 8.0 units 
Day 7 Total: 7.0 units 
```

**Test 2: Totals exactly equal to the limits**

```text
Number of appliances: 1

Appliance name: Heater
Units for day 1: 3
Units for day 2: 3
Units for day 3: 3
Units for day 4: 3
Units for day 5: 3
Units for day 6: 3
Units for day 7: 3

Daily consumption limit: 3
Weekly appliance limit: 21

--- WEEKLY CONSUMPTION MATRIX ---
Heater [3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0]

--- APPLIANCE TOTALS ---
Heater Weekly total: 21.0 units 

--- DAILY TOTALS ---
Day 1 Total: 3.0 units 
Day 2 Total: 3.0 units 
Day 3 Total: 3.0 units 
Day 4 Total: 3.0 units 
Day 5 Total: 3.0 units 
Day 6 Total: 3.0 units 
Day 7 Total: 3.0 units 
```

**Test 3: Mixed flags, one appliance**

```text
Number of appliances: 1

Appliance name: Oven
Units for day 1: 4
Units for day 2: 0
Units for day 3: 6
Units for day 4: 0
Units for day 5: 5
Units for day 6: 0
Units for day 7: 7

Daily consumption limit: 5
Weekly appliance limit: 20

--- WEEKLY CONSUMPTION MATRIX ---
Oven [4.0, 0.0, 6.0, 0.0, 5.0, 0.0, 7.0]

--- APPLIANCE TOTALS ---
Oven Weekly total: 22.0 units <- Exceeds weekly limit!

--- DAILY TOTALS ---
Day 1 Total: 4.0 units 
Day 2 Total: 0.0 units 
Day 3 Total: 6.0 units <- Daily limit exceeded!
Day 4 Total: 0.0 units 
Day 5 Total: 5.0 units 
Day 6 Total: 0.0 units 
Day 7 Total: 7.0 units <- Daily limit exceeded!
```

**Test 4: Decimal units**

```text
Number of appliances: 2

Appliance name: TV
Units for day 1: 1.5
Units for day 2: 2.5
Units for day 3: 0.5
Units for day 4: 1
Units for day 5: 1.5
Units for day 6: 2
Units for day 7: 3

Appliance name: Laptop
Units for day 1: 0.1
Units for day 2: 0.2
Units for day 3: 0.3
Units for day 4: 0.1
Units for day 5: 0.2
Units for day 6: 0.3
Units for day 7: 0.1

Daily consumption limit: 3
Weekly appliance limit: 10

--- WEEKLY CONSUMPTION MATRIX ---
TV [1.5, 2.5, 0.5, 1.0, 1.5, 2.0, 3.0]
Laptop [0.1, 0.2, 0.3, 0.1, 0.2, 0.3, 0.1]

--- APPLIANCE TOTALS ---
TV Weekly total: 12.0 units <- Exceeds weekly limit!
Laptop Weekly total: 1.3 units 

--- DAILY TOTALS ---
Day 1 Total: 1.6 units 
Day 2 Total: 2.7 units 
Day 3 Total: 0.8 units 
Day 4 Total: 1.1 units 
Day 5 Total: 1.7 units 
Day 6 Total: 2.3 units 
Day 7 Total: 3.1 units <- Daily limit exceeded!
```

**Test 5: Zero appliances**

```text
Number of appliances: 0

Daily consumption limit: 10
Weekly appliance limit: 50

--- WEEKLY CONSUMPTION MATRIX ---

--- APPLIANCE TOTALS ---

--- DAILY TOTALS ---
```

**Test 6: Non-numeric units (limitation)**

```text
Number of appliances: 1

Appliance name: Fan
Units for day 1: abc
Traceback (most recent call last):
  ...
ValueError: could not convert string to float: 'abc'
```

**Note:** float() raises a ValueError for non-numeric text. Reading the units inside a try/except ValueError loop would make the program ask again instead of stopping.

## 9. Conclusion

The program stores the weekly consumption of any number of appliances in a matrix, reports each appliance's weekly total and each day's total across all appliances, and flags the ones above the limits entered by the user. The test cases covered a typical case, totals exactly equal to the limits, a mix of flagged and unflagged values, decimal units and zero appliances, and all results matched an independent calculation. The program does not handle non-numeric input or negative values, and it prints totals without rounding. Input checks and formatted output (for example two decimal places) would make it more robust and easier to read.
