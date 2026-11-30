# Student Marks Analysis Program

**Name:** Shaik Subha Sarwar Mohiddin &nbsp;&nbsp; **Roll No.:** 26000739 &nbsp;&nbsp; **Date:**

## 1. Problem Statement

A class teacher needs a program to analyse the marks of a group of students. The program reads the number of students and subjects, then the marks of every student in every subject, and stores them as a matrix (one row per student, one column per subject). It must display the matrix, the total and average of each student, and the top performer (highest average). The teacher then enters a low-average limit, and the program displays the average of every subject and flags each subject whose average falls below that limit.

## 2. Objectives

- Read the number of students and subjects, and the marks of every student in every subject.

- Store the marks in a two-dimensional list (matrix) using nested loops, and display it.

- Calculate and display the total and average marks of each student.

- Identify the top performer, i.e. the student with the highest average.

- Read a low-average limit and calculate the average of each subject (column of the matrix).

- Flag every subject whose average is below the limit as a low-performance subject.

## 3. Assumptions

- The number of students and the number of subjects are whole numbers of at least 1. Zero for either one stops the program (see Tests 5 and 6).

- Marks are entered as whole numbers. A decimal or non-numeric mark is not handled and stops the program. The marks are not checked against a maximum such as 100.

- Averages are shown to two decimal places. If students tie for the highest average, the first one entered is the top performer.

- The low-average limit may be a decimal number. A subject is flagged only when its average is strictly below the limit.

## 4. Algorithm

1. Start.
2. Read students and subjects.
3. Create an empty list marks. For each student i, create an empty list row, read the marks for each subject j into it, and append row to marks.
4. Display the marks matrix, one row per line.
5. Create an empty list averages. For each student, calculate total = sum of the row and avg = total / subjects, append avg to averages and display the student's total and average.
6. Find the position of the largest value in averages (the first one if tied) and display that student as the top performer.
7. Read low_limit.
8. For each subject j (each column of the matrix), calculate avg = sum of the column / students and display it. If avg < low_limit, also display "Low Performance Subject!".
9. Stop.

## 5. Flowchart

![Flowchart](flowchart.png)

## 6. Pseudocode

```text
START
  READ students, subjects
  marks <- empty list
  FOR i <- 1 TO students DO
      row <- empty list
      FOR j <- 1 TO subjects DO
          READ mark
          append mark to row
      END FOR
      append row to marks
  END FOR
  PRINT "MARKS MATRIX"
  FOR EACH row IN marks DO
      PRINT row
  END FOR
  PRINT "STUDENT TOTALS AND AVERAGES"
  averages <- empty list
  FOR i <- 1 TO students DO
      total <- SUM(marks[i])
      avg <- total / subjects
      append avg to averages
      PRINT i, total, avg (2 decimals)
  END FOR
  top <- position of MAX(averages)   // first one if tied
  PRINT top + 1, averages[top]
  READ low_limit
  PRINT "SUBJECT AVERAGES"
  FOR j <- 1 TO subjects DO
      avg <- SUM(column j of marks) / students
      PRINT j, avg (2 decimals)
      IF avg < low_limit THEN
          PRINT "Low Performance Subject!"
      END IF
  END FOR
STOP
```

## 7. Python Source Code

```python
students = int(input("Number of students: "))
subjects = int(input("Number of subjects: "))
marks = [[int(input(f"Student {i + 1}, subject {j + 1} marks: ")) for j in range(subjects)]
         for i in range(students)]
print("\n--- MARKS MATRIX ---")
for row in marks:
    print(row)
print("\n--- STUDENT TOTALS AND AVERAGES ---")
averages = []
for i, row in enumerate(marks, 1):
    avg = sum(row) / subjects
    averages.append(avg)
    print(f"Student {i}  Total: {sum(row)}  Average: {avg:.2f}")
top = averages.index(max(averages))
print(f"\nTop Performer: Student {top + 1} (Average: {averages[top]:.2f})")
low_limit = float(input("\nLow average limit: "))
print("\n--- SUBJECT AVERAGES ---")
for j, column in enumerate(zip(*marks), 1):
    avg = sum(column) / students
    print(f"Subject {j} Average: {avg:.2f}", "<- Low Performance Subject!" if avg < low_limit else "")
```

## 8. Test Cases and Output

Each run below was executed with the source code above, and the console output is shown as captured.

For Tests 1 to 4 the printed matrix, totals, averages, top performer and subject averages were also checked automatically against an independently written calculation, and all matched.

| # | Input | Expected result | Status |
|---|-------|-----------------|--------|
| 1 | 3; 3; marks 80 70 90 / 60 50 40 / 90 95 85; limit 75 | Totals 240, 150, 270; averages 80.00, 50.00, 90.00; top Student 3; subject averages 76.67, 71.67, 71.67; subjects 2 and 3 flagged | Pass |
| 2 | 2; 2; marks 80 60 / 70 70; limit 70 | Both averages 70.00, so Student 1 (first) is top; subject averages 75.00, 65.00; subject 2 flagged | Pass |
| 3 | 1; 1; mark 55; limit 60 | Total 55, average 55.00, top Student 1; subject 1 average 55.00 flagged | Pass |
| 4 | 2; 2; marks 60 80 / 60 80; limit 60 | Subject 1 average 60.00 is not flagged (needs to be strictly below 60); subject 2 average 80.00 | Pass |
| 5 | 0 students; 3 subjects | Program stops with ValueError (max of an empty list) | Pass* |
| 6 | 2 students; 0 subjects | Program stops with ZeroDivisionError | Pass* |

* Behaves as expected for the code as written, which shows a limitation (see the notes under Tests 5 and 6).

**Working for Test 1**

- Student totals: 80 + 70 + 90 = 240; 60 + 50 + 40 = 150; 90 + 95 + 85 = 270. Averages: 240/3 = 80.00, 150/3 = 50.00, 270/3 = 90.00.
- Top performer: Student 3 (average 90.00).
- Subject averages: (80 + 60 + 90)/3 = 76.67; (70 + 50 + 95)/3 = 71.67; (90 + 40 + 85)/3 = 71.67.
- With a limit of 75, subjects 2 and 3 are below the limit, so they are flagged.

**Test 1: Three students, three subjects**

```text
Number of students: 3
Number of subjects: 3
Student 1, subject 1 marks: 80
Student 1, subject 2 marks: 70
Student 1, subject 3 marks: 90
Student 2, subject 1 marks: 60
Student 2, subject 2 marks: 50
Student 2, subject 3 marks: 40
Student 3, subject 1 marks: 90
Student 3, subject 2 marks: 95
Student 3, subject 3 marks: 85

--- MARKS MATRIX ---
[80, 70, 90]
[60, 50, 40]
[90, 95, 85]

--- STUDENT TOTALS AND AVERAGES ---
Student 1  Total: 240  Average: 80.00
Student 2  Total: 150  Average: 50.00
Student 3  Total: 270  Average: 90.00

Top Performer: Student 3 (Average: 90.00)

Low average limit: 75

--- SUBJECT AVERAGES ---
Subject 1 Average: 76.67 
Subject 2 Average: 71.67 <- Low Performance Subject!
Subject 3 Average: 71.67 <- Low Performance Subject!
```

**Test 2: Tie for top performer**

```text
Number of students: 2
Number of subjects: 2
Student 1, subject 1 marks: 80
Student 1, subject 2 marks: 60
Student 2, subject 1 marks: 70
Student 2, subject 2 marks: 70

--- MARKS MATRIX ---
[80, 60]
[70, 70]

--- STUDENT TOTALS AND AVERAGES ---
Student 1  Total: 140  Average: 70.00
Student 2  Total: 140  Average: 70.00

Top Performer: Student 1 (Average: 70.00)

Low average limit: 70

--- SUBJECT AVERAGES ---
Subject 1 Average: 75.00 
Subject 2 Average: 65.00 <- Low Performance Subject!
```

**Test 3: One student, one subject**

```text
Number of students: 1
Number of subjects: 1
Student 1, subject 1 marks: 55

--- MARKS MATRIX ---
[55]

--- STUDENT TOTALS AND AVERAGES ---
Student 1  Total: 55  Average: 55.00

Top Performer: Student 1 (Average: 55.00)

Low average limit: 60

--- SUBJECT AVERAGES ---
Subject 1 Average: 55.00 <- Low Performance Subject!
```

**Test 4: Subject average equal to the limit**

```text
Number of students: 2
Number of subjects: 2
Student 1, subject 1 marks: 60
Student 1, subject 2 marks: 80
Student 2, subject 1 marks: 60
Student 2, subject 2 marks: 80

--- MARKS MATRIX ---
[60, 80]
[60, 80]

--- STUDENT TOTALS AND AVERAGES ---
Student 1  Total: 140  Average: 70.00
Student 2  Total: 140  Average: 70.00

Top Performer: Student 1 (Average: 70.00)

Low average limit: 60

--- SUBJECT AVERAGES ---
Subject 1 Average: 60.00 
Subject 2 Average: 80.00 
```

**Test 5: Zero students (limitation)**

```text
Number of students: 0
Number of subjects: 3

--- MARKS MATRIX ---

--- STUDENT TOTALS AND AVERAGES ---
Traceback (most recent call last):
  ...
ValueError: max() iterable argument is empty
```

**Note:** with no students, averages is empty, so max(averages) fails. Checking that both counts are at least 1 before reading the marks would prevent this.

**Test 6: Zero subjects (limitation)**

```text
Number of students: 2
Number of subjects: 0

--- MARKS MATRIX ---
[]
[]

--- STUDENT TOTALS AND AVERAGES ---
Traceback (most recent call last):
  ...
ZeroDivisionError: division by zero
```

**Note:** with no subjects, each row is empty and the average divides by zero. The same check on the counts prevents this.

## 9. Conclusion

The program reads student marks into a matrix and reports each student's total and average, the top performer and the average of every subject, flagging subjects that fall below a limit chosen by the user. The test cases covered a typical class, a tie for top performer, the smallest possible input and a subject average exactly equal to the limit, and all outputs matched an independent calculation. The program does not validate its inputs: zero students or zero subjects, decimal or non-numeric marks, and marks outside a sensible range are not handled. Adding input checks with loops and try/except would make it more robust.
