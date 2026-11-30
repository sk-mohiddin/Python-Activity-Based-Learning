# Hospital Bill Calculator

*Python Lab Report*

## 1. Problem Statement

Write a program that reads a patient’s name, ID and age along with three charges (consultation, diagnostic and treatment). The program must reject negative charges, add the charges to get the total bill, apply a concession depending on the patient’s age and the bill amount, and find the final bill. It should then place the final bill in a Low, Medium or High billing category and print a formatted bill.

## 2. Objectives

- To read and process different types of input (text, integer and float).

- To use a for loop over a list to collect the three charges.

- To use a while loop for input validation (rejecting negative charges).

- To apply if/elif/else for the concession rules and the billing category.

- To display neatly formatted output using f-strings.

## 3. Assumptions

- All amounts are in rupees and are entered as numbers (decimals allowed).

- The patient ID is treated as text, and the age is a valid whole number.

- The three charges are entered in a fixed order: Consultation, Diagnostic, Treatment.

- A negative charge is not accepted; the user is asked again until a non-negative value is entered.

- Patients aged 60 or above get a 15% concession on the total.

- Other patients get a 10% concession only if the total is 10000 or more. The two concessions are never combined.

- The billing category is decided on the final bill: up to 5000 is Low, above 5000 up to 20000 is Medium, and above 20000 is High.

## 4. Algorithm

1. Start.
2. Read name, pid and age.
3. Set total = 0.
4. For each item in Consultation, Diagnostic, Treatment: read the charge; while the charge is negative, show an error and read it again; then add the charge to total.
5. If age ≥ 60, set concession = total × 0.15.
6. Otherwise, if total ≥ 10000, set concession = total × 0.10.
7. Otherwise, set concession = 0.
8. Calculate final = total − concession.
9. If final ≤ 5000, category is “Low”; else if final ≤ 20000, category is “Medium”; else category is “High”.
10. Print the patient details, total, concession, final bill and category.
11. Stop.

## 5. Flowchart

![Flowchart](flowchart.png)

## 6. Pseudocode

```text
START
  READ name, pid, age
  total ← 0
  FOR each item in [Consultation, Diagnostic, Treatment]
      READ charge
      WHILE charge < 0
          DISPLAY "Cannot be negative. Enter again"
          READ charge
      ENDWHILE
      total ← total + charge
  ENDFOR
  IF age ≥ 60 THEN
      concession ← total × 0.15
  ELSE IF total ≥ 10000 THEN
      concession ← total × 0.10
  ELSE
      concession ← 0
  ENDIF
  final ← total − concession
  IF final ≤ 5000 THEN category ← "Low"
  ELSE IF final ≤ 20000 THEN category ← "Medium"
  ELSE category ← "High"
  ENDIF
  PRINT name, pid, age, total, concession, final, category
END
```

## 7. Python Source Code

```python
name = input("Patient name: ")
pid = input("Patient ID: ")
age = int(input("Age: "))
total = 0
for item in ["Consultation", "Diagnostic", "Treatment"]:
    charge = float(input(f"{item} charges: "))
    while charge < 0:
        charge = float(input("Cannot be negative. Enter again: "))
    total += charge
# Concession: 15% for seniors, else 10% for bills of 10000+
if age >= 60:
    concession = total * 0.15
elif total >= 10000:
    concession = total * 0.10
else:
    concession = 0
final = total - concession
if final <= 5000:
    category = "Low"
elif final <= 20000:
    category = "Medium"
else:
    category = "High"
print("\n===== HOSPITAL BILL =====")
print(f"Patient : {name} (ID: {pid}), Age {age}")
print(f"Total        : {total:.2f}")
print(f"Concession   : {concession:.2f}")
print(f"Final Bill   : {final:.2f}")
print(f"Category     : {category} Billing Category")
```

## 8. Test Cases and Output

| # | Inputs (name, ID, age, charges) | Purpose | Expected result |
|---|----------------------------------|---------|-----------------|
| 1 | Ravi Kumar, P101, 45, 500, 1000, 1500 | Low bill, no concession | Total 3000.00, concession 0.00, final 3000.00, Low |
| 2 | Anita Rao, P102, 65, 2000, 3000, 5000 | Senior citizen (age ≥ 60) gets 15% | Total 10000.00, concession 1500.00, final 8500.00, Medium |
| 3 | Suresh Babu, P103, 59, 4000, 3000, 3000 | Boundary: age 59 and total exactly 10000 gets 10% | Total 10000.00, concession 1000.00, final 9000.00, Medium |
| 4 | Meena Iyer, P104, 30, 10000, 15000, 5000 | Large bill, 10% concession, High category | Total 30000.00, concession 3000.00, final 27000.00, High |
| 5 | Karan Singh, P105, 50, 1000, -200, 2000, 1500 | Negative charge rejected and re-entered | Prompt repeats after −200; total 4500.00, final 4500.00, Low |
| 6 | Divya Nair, P106, 30, 2000, 2000, 1000 | Boundary: final bill exactly 5000 | Total 5000.00, concession 0.00, final 5000.00, Low |
| 7 | Prakash Rao, P107, 60, 1000, 1000, 1000 | Boundary: age exactly 60 gets 15% | Total 3000.00, concession 450.00, final 2550.00, Low |

**Test Case 1: Output**

```text
Patient name: Ravi Kumar
Patient ID: P101
Age: 45
Consultation charges: 500
Diagnostic charges: 1000
Treatment charges: 1500

===== HOSPITAL BILL =====
Patient : Ravi Kumar (ID: P101), Age 45
Total        : 3000.00
Concession   : 0.00
Final Bill   : 3000.00
Category     : Low Billing Category
```

*Low bill, no concession.*

**Test Case 2: Output**

```text
Patient name: Anita Rao
Patient ID: P102
Age: 65
Consultation charges: 2000
Diagnostic charges: 3000
Treatment charges: 5000

===== HOSPITAL BILL =====
Patient : Anita Rao (ID: P102), Age 65
Total        : 10000.00
Concession   : 1500.00
Final Bill   : 8500.00
Category     : Medium Billing Category
```

*Senior citizen (age ≥ 60) gets 15%.*

**Test Case 3: Output**

```text
Patient name: Suresh Babu
Patient ID: P103
Age: 59
Consultation charges: 4000
Diagnostic charges: 3000
Treatment charges: 3000

===== HOSPITAL BILL =====
Patient : Suresh Babu (ID: P103), Age 59
Total        : 10000.00
Concession   : 1000.00
Final Bill   : 9000.00
Category     : Medium Billing Category
```

*Boundary: age 59 and total exactly 10000 gets 10%.*

**Test Case 4: Output**

```text
Patient name: Meena Iyer
Patient ID: P104
Age: 30
Consultation charges: 10000
Diagnostic charges: 15000
Treatment charges: 5000

===== HOSPITAL BILL =====
Patient : Meena Iyer (ID: P104), Age 30
Total        : 30000.00
Concession   : 3000.00
Final Bill   : 27000.00
Category     : High Billing Category
```

*Large bill, 10% concession, High category.*

**Test Case 5: Output**

```text
Patient name: Karan Singh
Patient ID: P105
Age: 50
Consultation charges: 1000
Diagnostic charges: -200
Cannot be negative. Enter again: 2000
Treatment charges: 1500

===== HOSPITAL BILL =====
Patient : Karan Singh (ID: P105), Age 50
Total        : 4500.00
Concession   : 0.00
Final Bill   : 4500.00
Category     : Low Billing Category
```

*Negative charge rejected and re-entered.*

**Test Case 6: Output**

```text
Patient name: Divya Nair
Patient ID: P106
Age: 30
Consultation charges: 2000
Diagnostic charges: 2000
Treatment charges: 1000

===== HOSPITAL BILL =====
Patient : Divya Nair (ID: P106), Age 30
Total        : 5000.00
Concession   : 0.00
Final Bill   : 5000.00
Category     : Low Billing Category
```

*Boundary: final bill exactly 5000.*

**Test Case 7: Output**

```text
Patient name: Prakash Rao
Patient ID: P107
Age: 60
Consultation charges: 1000
Diagnostic charges: 1000
Treatment charges: 1000

===== HOSPITAL BILL =====
Patient : Prakash Rao (ID: P107), Age 60
Total        : 3000.00
Concession   : 450.00
Final Bill   : 2550.00
Category     : Low Billing Category
```

*Boundary: age exactly 60 gets 15%.*

## 9. Conclusion

The program reads patient details and three charges, rejects negative values using a while loop, and calculates the total bill. It applies the correct concession (15% for seniors, otherwise 10% for bills of 10000 or more), finds the final bill and assigns a billing category. The test cases, including the boundary values 60 years, 10000 and 5000, confirm that every branch works as expected. The program could be improved by validating the age and handling non-numeric input with try/except, and by storing the charges in a dictionary to make the bill itemised.
