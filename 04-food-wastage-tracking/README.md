# Food Wastage Tracking Program

**Name:** Shaik Subha Sarwar Mohiddin &nbsp;&nbsp; **Roll No.:** 26000739 &nbsp;&nbsp; **Date:**

## 1. Problem Statement

A canteen wants to track how much of the food it prepares goes to waste. The program reads the number of days to be tracked and the acceptable wastage percentage. For each day it reads the number of meals prepared and the number of meals served, calculates the leftover meals and the wastage percentage (leftover divided by prepared, times 100), and reports whether the wastage is excessive, i.e. above the acceptable percentage. After all the days, it prints a final report with the total meals prepared, served and left over, and the overall wastage percentage.

## 2. Objectives

- Read the number of days and the acceptable wastage percentage.

- For each day, read the meals prepared and served and calculate the leftover meals.

- Calculate the daily wastage percentage and display it with the leftover.

- Display "Excessive food wastage!" when the daily wastage is above the acceptable percentage, otherwise "Acceptable wastage".

- Accumulate the totals and print a final report with the overall wastage percentage.

## 3. Assumptions

- The number of days is a whole number. Zero days is allowed and gives a report of zeros without an overall wastage line (Test 4).

- Meals prepared and served are whole numbers. Meals prepared must be greater than zero on every day (zero causes a division by zero, Test 6), and meals served should not exceed meals prepared. This is not checked (Test 5).

- The acceptable wastage is a percentage and may be a decimal. A day is excessive only when its wastage is strictly greater than the limit.

- Wastage percentages are displayed with two decimal places. The overall wastage is calculated from the totals, so it is not the average of the daily percentages.

## 4. Algorithm

1. Start.
2. Read days and the acceptable wastage limit. Set prepared_total = 0 and served_total = 0.
3. For each day i from 1 to days:
   - a) Read prepared and served.
   - b) leftover = prepared - served and wastage = leftover / prepared × 100.
   - c) Add prepared and served to prepared_total and served_total.
   - d) Display the leftover and the wastage (two decimals).
   - e) If wastage > limit, display "Excessive food wastage!", otherwise display "Acceptable wastage".
4. Calculate leftover_total = prepared_total - served_total.
5. Display the totals prepared, served and leftover.
6. If prepared_total > 0, display the overall wastage = leftover_total / prepared_total × 100 (two decimals).
7. Stop.

## 5. Flowchart

![Flowchart](flowchart.png)

## 6. Pseudocode

```text
START
  READ days
  READ limit
  prepared_total <- 0
  served_total <- 0
  FOR i <- 1 TO days DO
      READ prepared
      READ served
      leftover <- prepared - served
      wastage <- leftover / prepared * 100
      prepared_total <- prepared_total + prepared
      served_total <- served_total + served
      PRINT leftover, wastage (2 decimals)
      IF wastage > limit THEN
          PRINT "Excessive food wastage!"
      ELSE
          PRINT "Acceptable wastage"
      END IF
  END FOR
  leftover_total <- prepared_total - served_total
  PRINT "FINAL REPORT"
  PRINT prepared_total, served_total, leftover_total
  IF prepared_total > 0 THEN
      PRINT leftover_total / prepared_total * 100 (2 decimals)
  END IF
STOP
```

## 7. Python Source Code

```python
days = int(input("Number of days: "))
limit = float(input("Acceptable wastage %: "))
prepared_total = served_total = 0
for i in range(1, days + 1):
    prepared = int(input(f"\nDay {i} meals prepared: "))
    served = int(input("Meals served: "))
    leftover = prepared - served
    wastage = leftover / prepared * 100
    prepared_total += prepared
    served_total += served
    print(f"Leftover: {leftover}, Wastage: {wastage:.2f}%")
    print("Status:", "Excessive food wastage!" if wastage > limit else "Acceptable wastage")
leftover_total = prepared_total - served_total
print("\n----- FINAL REPORT -----")
print("Total prepared:", prepared_total)
print("Total served:", served_total)
print("Total leftover:", leftover_total)
if prepared_total > 0:
    print(f"Overall wastage: {leftover_total / prepared_total * 100:.2f}%")
```

## 8. Test Cases and Output

Each run below was executed with the source code above, and the console output is shown as captured.

For Tests 1 to 4 every printed leftover, percentage, status, total and overall figure was also checked automatically against an independent calculation using exact fractions, and all matched.

| # | Input | Expected result | Status |
|---|-------|-----------------|--------|
| 1 | 3 days; limit 10; (prepared, served): (100, 95), (200, 170), (150, 135) | Daily wastage 5.00%, 15.00%, 10.00% (only day 2 excessive); totals 450, 400, 50; overall 11.11% | Pass |
| 2 | 1 day; limit 5; (50, 50) | Leftover 0, wastage 0.00%, acceptable; overall 0.00% | Pass |
| 3 | 1 day; limit 20; (80, 0) | Leftover 80, wastage 100.00%, excessive; overall 100.00% | Pass |
| 4 | 0 days; limit 10 | No daily lines; all totals 0; the overall wastage line is skipped | Pass |
| 5 | 1 day; limit 5; (100, 110) | Negative leftover and wastage are accepted and reported as Acceptable | Pass* |
| 6 | 1 day; limit 5; (0, 0) | Program stops with ZeroDivisionError | Pass* |

* Behaves as expected for the code as written, which shows a limitation (see the notes under Tests 5 and 6).

**Working for Test 1**

- Day 1: 100 - 95 = 5 left over, 5/100 = 5.00%. Day 2: 200 - 170 = 30, 30/200 = 15.00%. Day 3: 150 - 135 = 15, 15/150 = 10.00%.
- With a limit of 10, only day 2 is excessive. Day 3 equals the limit exactly, so it is acceptable.
- Totals: prepared 450, served 400, leftover 50. Overall wastage = 50/450 × 100 = 11.11%, which is not the same as the average of the daily percentages (10.00%).

**Test 1: Three days, one at the limit**

```text
Number of days: 3
Acceptable wastage %: 10

Day 1 meals prepared: 100
Meals served: 95
Leftover: 5, Wastage: 5.00%
Status: Acceptable wastage

Day 2 meals prepared: 200
Meals served: 170
Leftover: 30, Wastage: 15.00%
Status: Excessive food wastage!

Day 3 meals prepared: 150
Meals served: 135
Leftover: 15, Wastage: 10.00%
Status: Acceptable wastage

----- FINAL REPORT -----
Total prepared: 450
Total served: 400
Total leftover: 50
Overall wastage: 11.11%
```

**Test 2: No wastage**

```text
Number of days: 1
Acceptable wastage %: 5

Day 1 meals prepared: 50
Meals served: 50
Leftover: 0, Wastage: 0.00%
Status: Acceptable wastage

----- FINAL REPORT -----
Total prepared: 50
Total served: 50
Total leftover: 0
Overall wastage: 0.00%
```

**Test 3: Everything wasted**

```text
Number of days: 1
Acceptable wastage %: 20

Day 1 meals prepared: 80
Meals served: 0
Leftover: 80, Wastage: 100.00%
Status: Excessive food wastage!

----- FINAL REPORT -----
Total prepared: 80
Total served: 0
Total leftover: 80
Overall wastage: 100.00%
```

**Test 4: Zero days**

```text
Number of days: 0
Acceptable wastage %: 10

----- FINAL REPORT -----
Total prepared: 0
Total served: 0
Total leftover: 0
```

**Test 5: Served more than prepared (limitation)**

```text
Number of days: 1
Acceptable wastage %: 5

Day 1 meals prepared: 100
Meals served: 110
Leftover: -10, Wastage: -10.00%
Status: Acceptable wastage

----- FINAL REPORT -----
Total prepared: 100
Total served: 110
Total leftover: -10
Overall wastage: -10.00%
```

**Note:** when served is larger than prepared, the leftover and wastage become negative and the day is reported as acceptable. A check that served <= prepared (and that prepared is greater than 0) before calculating would reject such input.

**Test 6: Zero meals prepared (limitation)**

```text
Number of days: 1
Acceptable wastage %: 5

Day 1 meals prepared: 0
Meals served: 0
Traceback (most recent call last):
  ...
ZeroDivisionError: division by zero
```

**Note:** the check if prepared_total > 0 at the end only protects the overall figure (it is what makes Test 4 work). The daily calculation leftover / prepared has no such check, so a day with 0 meals prepared stops the program.

## 9. Conclusion

The program tracks food wastage over any number of days, reports the leftover and wastage percentage for each day with an excessive or acceptable status, and prints a final report with totals and the overall wastage. The test cases covered a day exactly at the limit, no wastage, total wastage and zero days, and all results matched an independent calculation. The program does not validate its input: a day with zero meals prepared stops it, and more meals served than prepared gives negative wastage. Adding input checks inside the loop would make it more reliable.
