# Electricity Bill Calculator

*Python Lab Report*

## 1. Problem Statement

Write a program that reads the units of electricity consumed in each of six months (Jan to Jun), calculates each month’s bill using slab-wise tariff rates, and finds the average bill. The program should also flag months where the bill jumps sharply compared to the previous month.

## 2. Objectives

- To apply conditional statements (if/elif/else) for slab-based tariff calculation.

- To use loops and lists to process monthly data.

- To compute a fixed charge, a surcharge and a rebate within a bill.

- To calculate the average and use it to detect unusual increases.

## 3. Assumptions

- Exactly 6 months of data are entered, and units are whole numbers.

- Slab rates: first 100 units at ₹2, next 100 at ₹3, next 100 at ₹5, and above 300 at ₹7 per unit.

- A fixed charge of ₹50 is added every month.

- A 5% surcharge is applied on the energy charge.

- A rebate of ₹20 applies only if units ≤ 100.

- A month is “unusual” if its bill is more than 30% of the average bill higher than the previous month’s bill.

- The user enters valid, non-negative numbers.

## 4. Algorithm

1. Start.
2. Create the list of months and an empty list bills.
3. For each month, read units.
4. Calculate energy: if units ≤ 100, energy = units × 2; else if units ≤ 200, energy = 200 + (units − 100) × 3; else if units ≤ 300, energy = 500 + (units − 200) × 5; else energy =
5. + (units − 300) × 7.
6. Calculate bill = energy + 50 + 5% of energy.
7. If units ≤ 100, subtract 20 from the bill.
8. Store the bill in bills and display it.
9. After all months, calculate average = sum(bills) / 6 and display it.
10. For each month from the 2nd onwards, if bills[i] − bills[i−1] > 0.30 × average, print “unusual increase”.
11. Stop.

## 5. Flowchart

![Flowchart](flowchart.png)

## 6. Pseudocode

```text
START
  months ← [Jan, Feb, Mar, Apr, May, Jun]
  bills ← empty list
  FOR each month in months
      READ units
      IF units ≤ 100 THEN energy ← units × 2
      ELSE IF units ≤ 200 THEN energy ← 200 + (units − 100) × 3
      ELSE IF units ≤ 300 THEN energy ← 500 + (units − 200) × 5
      ELSE energy ← 1000 + (units − 300) × 7
      ENDIF
      bill ← energy + 50 + energy × 0.05
      IF units ≤ 100 THEN bill ← bill − 20
      APPEND bill to bills
      PRINT month, bill
  ENDFOR
  average ← SUM(bills) / LENGTH(bills)
  PRINT average
  FOR i ← 1 TO 5
      IF bills[i] − bills[i−1] > 0.30 × average THEN
          PRINT months[i], "unusual increase"
      ENDIF
  ENDFOR
END
```

## 7. Python Source Code

```python
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
bills = []
for month in months:
    units = int(input(f"Units for {month}: "))
    # Slab charges
    if units <= 100:
        energy = units * 2
    elif units <= 200:
        energy = 200 + (units - 100) * 3
    elif units <= 300:
        energy = 500 + (units - 200) * 5
    else:
        energy = 1000 + (units - 300) * 7
    bill = energy + 50 + energy * 0.05      # fixed charge + 5% surcharge
    if units <= 100:
        bill -= 20                          # rebate
    bills.append(bill)
    print(f"{month} bill: {bill:.2f}")
average = sum(bills) / len(bills)
print(f"\nAverage bill: {average:.2f}")
# Flag big jumps
for i in range(1, len(bills)):
    if bills[i] - bills[i - 1] > average * 0.30:
        print(f"{months[i]}: unusual increase")
```

## 8. Test Cases and Output

| # | Input units (Jan to Jun) | Purpose | Expected result |
|---|--------------------------|---------|-----------------|
| 1 | 80, 150, 250, 350, 100, 450 | Covers all four slabs and the rebate | Mar, Apr and Jun flagged as unusual increases |
| 2 | 120, 120, 120, 120, 120, 120 | Constant usage | Every bill is 323.00, average 323.00, nothing flagged |
| 3 | 0, 300, 301, 100, 200, 101 | Boundary values of the slabs and rebate | Feb and May flagged as unusual increases |

**Test Case 1: Output**

```text
Units for Jan: 80
Jan bill: 198.00
Units for Feb: 150
Feb bill: 417.50
Units for Mar: 250
Mar bill: 837.50
Units for Apr: 350
Apr bill: 1467.50
Units for May: 100
May bill: 240.00
Units for Jun: 450
Jun bill: 2202.50

Average bill: 893.83
Mar: unusual increase
Apr: unusual increase
Jun: unusual increase
```

*Threshold = 0.30 × 893.83 ≈ 268.15. Feb's jump (219.50) is below it, so Feb is not flagged; Mar (+420.00), Apr (+630.00) and Jun (+1962.50) exceed it.*

**Test Case 2: Output**

```text
Units for Jan: 120
Jan bill: 323.00
Units for Feb: 120
Feb bill: 323.00
Units for Mar: 120
Mar bill: 323.00
Units for Apr: 120
Apr bill: 323.00
Units for May: 120
May bill: 323.00
Units for Jun: 120
Jun bill: 323.00

Average bill: 323.00
```

*Constant usage gives equal bills, so no month exceeds the threshold and no warning is printed.*

**Test Case 3: Output**

```text
Units for Jan: 0
Jan bill: 30.00
Units for Feb: 300
Feb bill: 1100.00
Units for Mar: 301
Mar bill: 1107.35
Units for Apr: 100
Apr bill: 240.00
Units for May: 200
May bill: 575.00
Units for Jun: 101
Jun bill: 263.15

Average bill: 552.58
Feb: unusual increase
May: unusual increase
```

*Threshold = 0.30 × 552.58 ≈ 165.77. Feb (+1070.00) and May (+335.00) exceed it; Mar's rise (+7.35) does not, and Apr and Jun are decreases.*

## 9. Conclusion

The program calculates monthly electricity bills correctly using slab rates, a fixed charge, a surcharge and a conditional rebate. It computes the average bill and flags months with abnormal increases. It shows how conditionals, loops and lists work together in a practical problem. It could be improved with input validation (rejecting negative or non-numeric entries) and by comparing increases against the previous month’s bill instead of the average.
