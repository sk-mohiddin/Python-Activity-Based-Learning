# Attendance Eligibility Checker

*Python Lab Report*

## 1. Problem Statement

Write a program that reads the number of classes a student has attended, the total number of classes conducted and the eligibility percentage required to sit the exam. The program should validate the input, calculate the current attendance percentage and report whether the student is eligible. If the student is not eligible, it should also find how many more classes must be held, with the student attending at 100%, 90% or 80% of them, to reach the required percentage.

## 2. Objectives

- To use a while loop to validate input and repeat the input until it is valid.

- To calculate a percentage and display it using formatted output.

- To apply if/else to decide eligibility.

- To use a for loop over a list of attendance rates.

- To use math.ceil() to round up a result to a whole number of classes.

## 3. Assumptions

- Classes attended and total classes conducted are whole numbers; the eligibility percentage may be a decimal.

- Valid input means 0 ≤ attended ≤ conducted, conducted > 0, and 0 < eligibility percentage ≤ 100. Otherwise all three values are asked again.

- Current attendance = attended / conducted × 100.

- A student whose attendance equals the eligibility percentage exactly is eligible.

- For the future scenario, the student attends the given rate (100%, 90% or 80%) of all future classes. The result is treated as an average rate, so it does not need to be a whole number of attended classes.

- The classes needed is the smallest whole number of future classes, rounded up, after which attendance reaches the threshold: (threshold × conducted − 100 × attended) / (rate − threshold).

- If the rate is less than or equal to the threshold, attendance can never rise to the threshold, so “Cannot reach threshold” is shown.

## 4. Algorithm

1. Start.
2. Read attended, conducted and threshold.
3. While attended < 0, or conducted ≤ 0, or attended > conducted, or threshold is not in the range (0, 100]: display “Invalid input. Enter again.” and read the three values again.
4. Calculate current = attended / conducted × 100 and display it.
5. If current ≥ threshold, display “Status: Eligible” and go to step 7.
6. Otherwise, display “Status: Not Eligible”. For each rate in 100, 90, 80: if rate ≤ threshold, display “Cannot reach threshold”; else calculate needed = ceil((threshold × conducted − 100 × attended) / (rate − threshold)) and display it.
7. Stop.

## 5. Flowchart

![Flowchart](flowchart.png)

## 6. Pseudocode

```text
START
  READ attended, conducted, threshold
  WHILE attended < 0 OR conducted ≤ 0 OR attended > conducted OR threshold ≤ 0 OR threshold > 100
      DISPLAY "Invalid input. Enter again."
      READ attended, conducted, threshold
  ENDWHILE
  current ← attended / conducted × 100
  PRINT current
  IF current ≥ threshold THEN
      PRINT "Eligible"
  ELSE
      PRINT "Not Eligible"
      FOR each rate in [100, 90, 80]
          IF rate ≤ threshold THEN
              PRINT rate, "Cannot reach threshold"
          ELSE
              needed ← CEIL((threshold × conducted − 100 × attended) / (rate − threshold))
              PRINT rate, needed
          ENDIF
      ENDFOR
  ENDIF
END
```

## 7. Python Source Code

```python
import math
attended = int(input("Classes attended: "))
conducted = int(input("Total classes conducted: "))
threshold = float(input("Eligibility percentage: "))
while attended < 0 or conducted <= 0 or attended > conducted or not 0 < threshold <= 100:
    print("Invalid input. Enter again.")
    attended = int(input("Classes attended: "))
    conducted = int(input("Total classes conducted: "))
    threshold = float(input("Eligibility percentage: "))
current = attended / conducted * 100
print(f"\nCurrent Attendance: {current:.2f}%")
if current >= threshold:
    print("Status: Eligible")
else:
    print("Status: Not Eligible")
    print("\nClasses needed at each future attendance rate:")
    for rate in [100, 90, 80]:
        if rate <= threshold:
            print(f"{rate}% attendance: Cannot reach threshold")
        else:
            needed = math.ceil((threshold * conducted - 100 * attended) / (rate - threshold))
            print(f"{rate}% attendance: {needed} classes")
```

## 8. Test Cases and Output

| # | Inputs (attended, conducted, threshold) | Purpose | Expected result |
|---|------------------------------------------|---------|-----------------|
| 1 | 40, 50, 75 | Already eligible | 80.00%, Eligible |
| 2 | 30, 50, 75 | Not eligible, exact division in every case | 60.00%; 30, 50 and 150 classes |
| 3 | 32, 50, 75 | Result needs rounding up (ceil) | 64.00%; 22, 37 (36.67 rounded up) and 110 classes |
| 4 | 30, 40, 75 | Boundary: attendance exactly equals the threshold | 75.00%, Eligible |
| 5 | 20, 30, 80 | Boundary: the 80% rate equals the threshold | 66.67%; 20 and 40 classes; 80% cannot reach |
| 6 | 40, 50, 90 | Higher threshold: 90% and 80% rates fall short | 80.00%; 50 classes at 100%; 90% and 80% cannot reach |
| 7 | 60, 50, 75 then 30, 50, 120 then 30, 50, 75 | Invalid input (attended > conducted, threshold > 100) is re-entered | Message shown twice; then 60.00%; 30, 50 and 150 classes |
| 8 | 49, 50, 100 | Threshold of 100%: no rate can reach it | 98.00%; all three rates cannot reach |

**Test Case 1: Output**

```text
Classes attended: 40
Total classes conducted: 50
Eligibility percentage: 75

Current Attendance: 80.00%
Status: Eligible
```

*Already eligible.*

**Test Case 2: Output**

```text
Classes attended: 30
Total classes conducted: 50
Eligibility percentage: 75

Current Attendance: 60.00%
Status: Not Eligible

Classes needed at each future attendance rate:
100% attendance: 30 classes
90% attendance: 50 classes
80% attendance: 150 classes
```

*Not eligible, exact division in every case.*

**Test Case 3: Output**

```text
Classes attended: 32
Total classes conducted: 50
Eligibility percentage: 75

Current Attendance: 64.00%
Status: Not Eligible

Classes needed at each future attendance rate:
100% attendance: 22 classes
90% attendance: 37 classes
80% attendance: 110 classes
```

*Result needs rounding up (ceil).*

**Test Case 4: Output**

```text
Classes attended: 30
Total classes conducted: 40
Eligibility percentage: 75

Current Attendance: 75.00%
Status: Eligible
```

*Boundary: attendance exactly equals the threshold.*

**Test Case 5: Output**

```text
Classes attended: 20
Total classes conducted: 30
Eligibility percentage: 80

Current Attendance: 66.67%
Status: Not Eligible

Classes needed at each future attendance rate:
100% attendance: 20 classes
90% attendance: 40 classes
80% attendance: Cannot reach threshold
```

*Boundary: the 80% rate equals the threshold.*

**Test Case 6: Output**

```text
Classes attended: 40
Total classes conducted: 50
Eligibility percentage: 90

Current Attendance: 80.00%
Status: Not Eligible

Classes needed at each future attendance rate:
100% attendance: 50 classes
90% attendance: Cannot reach threshold
80% attendance: Cannot reach threshold
```

*Higher threshold: 90% and 80% rates fall short.*

**Test Case 7: Output**

```text
Classes attended: 60
Total classes conducted: 50
Eligibility percentage: 75
Invalid input. Enter again.
Classes attended: 30
Total classes conducted: 50
Eligibility percentage: 120
Invalid input. Enter again.
Classes attended: 30
Total classes conducted: 50
Eligibility percentage: 75

Current Attendance: 60.00%
Status: Not Eligible

Classes needed at each future attendance rate:
100% attendance: 30 classes
90% attendance: 50 classes
80% attendance: 150 classes
```

*Invalid input (attended > conducted, threshold > 100) is re-entered.*

**Test Case 8: Output**

```text
Classes attended: 49
Total classes conducted: 50
Eligibility percentage: 100

Current Attendance: 98.00%
Status: Not Eligible

Classes needed at each future attendance rate:
100% attendance: Cannot reach threshold
90% attendance: Cannot reach threshold
80% attendance: Cannot reach threshold
```

*Threshold of 100%: no rate can reach it.*

## 9. Conclusion

The program validates the input with a while loop, calculates the current attendance and decides eligibility. For students who are not eligible, it works out how many more classes are required at 100%, 90% and 80% future attendance, rounding up with math.ceil() and recognising rates that can never reach the threshold. The test cases, including exact-threshold, rounding, invalid-input and 100% threshold cases, show that every branch works correctly. The program could be improved by handling non-numeric input with try/except and by letting the user choose the future attendance rates.
