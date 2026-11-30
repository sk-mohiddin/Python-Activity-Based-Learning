# Employee Salary Statement

*Python Lab Report*

## 1. Problem Statement

Write a program that reads an employee’s name and ID along with the basic salary, allowances, overtime hours, overtime rate per hour and incentives. The program should calculate the gross salary, find the income tax using progressive (slab-wise) rates, deduct the provident fund (PF), and compute the net salary. A formatted salary statement should then be printed.

## 2. Objectives

- To read and process text and numeric (float) input.

- To perform arithmetic calculations for gross salary, PF and net salary.

- To apply if/elif/else to implement progressive tax slabs.

- To understand how slab boundaries and fixed base amounts keep the tax continuous.

- To display neatly formatted output using f-strings.

## 3. Assumptions

- All amounts are in rupees; salary, allowances, overtime hours, overtime rate and incentives are valid non-negative numbers.

- The employee ID is treated as text.

- Overtime pay = overtime hours × overtime rate per hour.

- Gross salary = basic + allowances + overtime pay + incentives.

- Income tax is calculated on the gross salary using progressive slabs: nil up to 20000, 5% on the part from 20000 to 40000, 10% on the part from 40000 to 70000, and 15% on the part above 70000. The fixed amounts 1000 and 4000 are the tax already due on the lower slabs.

- The PF deduction is 12% of the basic salary only.

- There are no other deductions, and net salary = gross − tax − PF.

## 4. Algorithm

1. Start.
2. Read name and emp_id.
3. Read basic, allowances, ot_hours, ot_rate and incentives.
4. Calculate gross = basic + allowances + ot_hours × ot_rate + incentives.
5. If gross ≤ 20000, set tax = 0.
6. Otherwise, if gross ≤ 40000, set tax = (gross − 20000) × 0.05.
7. Otherwise, if gross ≤ 70000, set tax = 1000 + (gross − 40000) × 0.10.
8. Otherwise, set tax = 4000 + (gross − 70000) × 0.15.
9. Calculate pf = basic × 0.12.
10. Calculate net = gross − tax − pf.
11. Print the employee details, gross salary, income tax, PF deduction and net salary.
12. Stop.

## 5. Flowchart

![Flowchart](flowchart.png)

## 6. Pseudocode

```text
START
  READ name, emp_id
  READ basic, allowances, ot_hours, ot_rate, incentives
  gross ← basic + allowances + ot_hours × ot_rate + incentives
  IF gross ≤ 20000 THEN
      tax ← 0
  ELSE IF gross ≤ 40000 THEN
      tax ← (gross − 20000) × 0.05
  ELSE IF gross ≤ 70000 THEN
      tax ← 1000 + (gross − 40000) × 0.10
  ELSE
      tax ← 4000 + (gross − 70000) × 0.15
  ENDIF
  pf ← basic × 0.12
  net ← gross − tax − pf
  PRINT name, emp_id, gross, tax, pf, net
END
```

## 7. Python Source Code

```python
name = input("Employee name: ")
emp_id = input("Employee ID: ")
basic = float(input("Basic salary: "))
allowances = float(input("Allowances: "))
ot_hours = float(input("Overtime hours: "))
ot_rate = float(input("Overtime rate per hour: "))
incentives = float(input("Incentives: "))
gross = basic + allowances + ot_hours * ot_rate + incentives
# Progressive tax: 0% up to 20000, 5% to 40000, 10% to 70000, 15% above
if gross <= 20000:
    tax = 0
elif gross <= 40000:
    tax = (gross - 20000) * 0.05
elif gross <= 70000:
    tax = 1000 + (gross - 40000) * 0.10
else:
    tax = 4000 + (gross - 70000) * 0.15
pf = basic * 0.12
net = gross - tax - pf
print("\n===== SALARY STATEMENT =====")
print(f"Employee : {name} (ID: {emp_id})")
print(f"Gross Salary : {gross:.2f}")
print(f"Income Tax   : {tax:.2f}")
print(f"PF Deduction : {pf:.2f}")
print(f"Net Salary   : {net:.2f}")
```

## 8. Test Cases and Output

| # | Inputs (name, ID, basic, allowances, OT hrs, OT rate, incentives) | Purpose | Expected result |
|---|-------------------------------------------------------------------|---------|-----------------|
| 1 | Asha Reddy, E101, 12000, 3000, 5, 100, 1000 | Gross below 20000, so no tax | Gross 16500.00, tax 0.00, PF 1440.00, net 15060.00 |
| 2 | Ravi Teja, E102, 20000, 5000, 10, 200, 3000 | Gross in the 5% slab | Gross 30000.00, tax 500.00, PF 2400.00, net 27100.00 |
| 3 | Sana Khan, E103, 30000, 10000, 10, 300, 5000 | Gross in the 10% slab | Gross 48000.00, tax 1800.00, PF 3600.00, net 42600.00 |
| 4 | Mohan Das, E104, 50000, 20000, 20, 500, 10000 | Gross above 70000, 15% slab | Gross 90000.00, tax 7000.00, PF 6000.00, net 77000.00 |
| 5 | Divya Nair, E105, 15000, 3000, 0, 150, 2000 | Boundary: gross exactly 20000 (no overtime) | Gross 20000.00, tax 0.00, PF 1800.00, net 18200.00 |
| 6 | Karan Singh, E106, 25000, 10000, 10, 100, 4000 | Boundary: gross exactly 40000 | Gross 40000.00, tax 1000.00, PF 3000.00, net 36000.00 |
| 7 | Meena Iyer, E107, 40000, 20000, 20, 250, 5000 | Boundary: gross exactly 70000 | Gross 70000.00, tax 4000.00, PF 4800.00, net 61200.00 |

**Test Case 1: Output**

```text
Employee name: Asha Reddy
Employee ID: E101
Basic salary: 12000
Allowances: 3000
Overtime hours: 5
Overtime rate per hour: 100
Incentives: 1000

===== SALARY STATEMENT =====
Employee : Asha Reddy (ID: E101)
Gross Salary : 16500.00
Income Tax   : 0.00
PF Deduction : 1440.00
Net Salary   : 15060.00
```

*Gross below 20000, so no tax.*

**Test Case 2: Output**

```text
Employee name: Ravi Teja
Employee ID: E102
Basic salary: 20000
Allowances: 5000
Overtime hours: 10
Overtime rate per hour: 200
Incentives: 3000

===== SALARY STATEMENT =====
Employee : Ravi Teja (ID: E102)
Gross Salary : 30000.00
Income Tax   : 500.00
PF Deduction : 2400.00
Net Salary   : 27100.00
```

*Gross in the 5% slab.*

**Test Case 3: Output**

```text
Employee name: Sana Khan
Employee ID: E103
Basic salary: 30000
Allowances: 10000
Overtime hours: 10
Overtime rate per hour: 300
Incentives: 5000

===== SALARY STATEMENT =====
Employee : Sana Khan (ID: E103)
Gross Salary : 48000.00
Income Tax   : 1800.00
PF Deduction : 3600.00
Net Salary   : 42600.00
```

*Gross in the 10% slab.*

**Test Case 4: Output**

```text
Employee name: Mohan Das
Employee ID: E104
Basic salary: 50000
Allowances: 20000
Overtime hours: 20
Overtime rate per hour: 500
Incentives: 10000

===== SALARY STATEMENT =====
Employee : Mohan Das (ID: E104)
Gross Salary : 90000.00
Income Tax   : 7000.00
PF Deduction : 6000.00
Net Salary   : 77000.00
```

*Gross above 70000, 15% slab.*

**Test Case 5: Output**

```text
Employee name: Divya Nair
Employee ID: E105
Basic salary: 15000
Allowances: 3000
Overtime hours: 0
Overtime rate per hour: 150
Incentives: 2000

===== SALARY STATEMENT =====
Employee : Divya Nair (ID: E105)
Gross Salary : 20000.00
Income Tax   : 0.00
PF Deduction : 1800.00
Net Salary   : 18200.00
```

*Boundary: gross exactly 20000 (no overtime).*

**Test Case 6: Output**

```text
Employee name: Karan Singh
Employee ID: E106
Basic salary: 25000
Allowances: 10000
Overtime hours: 10
Overtime rate per hour: 100
Incentives: 4000

===== SALARY STATEMENT =====
Employee : Karan Singh (ID: E106)
Gross Salary : 40000.00
Income Tax   : 1000.00
PF Deduction : 3000.00
Net Salary   : 36000.00
```

*Boundary: gross exactly 40000.*

**Test Case 7: Output**

```text
Employee name: Meena Iyer
Employee ID: E107
Basic salary: 40000
Allowances: 20000
Overtime hours: 20
Overtime rate per hour: 250
Incentives: 5000

===== SALARY STATEMENT =====
Employee : Meena Iyer (ID: E107)
Gross Salary : 70000.00
Income Tax   : 4000.00
PF Deduction : 4800.00
Net Salary   : 61200.00
```

*Boundary: gross exactly 70000.*

## 9. Conclusion

The program reads the salary components, calculates the gross salary and applies progressive tax slabs so that each slab is taxed only on the amount falling within it. It then deducts the PF and prints the net salary in a clear statement. The test cases, including the boundary values 20000, 40000 and 70000, show that the tax is continuous across slabs and every branch works correctly. The program could be improved by rejecting negative or non-numeric input with while and try/except, and by adding other deductions to make the statement more realistic.
