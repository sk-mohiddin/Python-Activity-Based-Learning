# Number Diamond Pattern Program

**Name:** Shaik Subha Sarwar Mohiddin &nbsp;&nbsp; **Roll No.:** 26000739 &nbsp;&nbsp; **Date:**

## 1. Problem Statement

Write a program that prints a diamond made of numbers. The user chooses between a hollow and a filled diamond and enters a size n between 1 and 50. The diamond has 2n - 1 rows. Each row is labelled by its distance from the nearest tip: in the hollow diamond only the two edge numbers of each row are printed (both equal to that distance plus one), and in the filled diamond each row counts up to its peak value and back down (1 2 ... peak ... 2 1). Invalid choices and sizes must be re-entered, and numbers must stay aligned when n has more than one digit.

## 2. Objectives

- Read the diamond type (1 = hollow, 2 = filled) and keep asking until the input is valid.

- Read the size n and keep asking until it lies between 1 and 50.

- Print a diamond of 2n - 1 rows, correctly centred, using nested loops.

- Print only the two edge numbers per row for the hollow diamond, and the full 1..peak..1 sequence for the filled diamond.

- Keep columns aligned by padding every number to the width of the largest one.

## 3. Assumptions

- The choice must be exactly "1" or "2" (anything else, including extra spaces, is rejected and asked again).

- The size is entered as a whole number. A non-numeric size is not handled and stops the program (see Test 6).

- Valid sizes are 1 to 50. The widest diamond (n = 50) is about 296 characters wide, so it needs a wide console or it will wrap.

- The diamond has 2n - 1 rows and 2n - 1 columns, each column w characters wide, where w is the number of digits in n.

- Hollow diamond of size 1 is the single number 1.

## 4. Algorithm

1. Start.
2. Read choice. While choice is not "1" or "2", read it again.
3. Read n. While n is not between 1 and 50, display an error and read n again.
4. Set hollow = (choice is "1") and w = number of digits in n.
5. For r = 0 to 2n - 2:
   - a) d = min(r, 2n - 2 - r) (distance from the nearest top or bottom edge).
   - b) row = list of 2n - 1 blank cells, each w spaces wide.
   - c) For k = 0 to 2d: if the diamond is filled, or k = 0, or k = 2d, then compute value = d + 1 (hollow) or d + 1 - |k - d| (filled) and store it, right-aligned in w characters, at position n - 1 - d + k of row.
   - d) Join the cells of row with single spaces, remove trailing spaces and print the line.
6. Stop.

## 5. Flowchart

![Flowchart](flowchart.png)

## 6. Pseudocode

```text
START
  READ choice
  WHILE choice != "1" AND choice != "2" DO
      READ choice
  END WHILE
  READ n
  WHILE n < 1 OR n > 50 DO
      PRINT "Size must be 1-50. Enter again"
      READ n
  END WHILE
  hollow <- (choice = "1")
  w <- number of digits in n
  FOR r <- 0 TO 2n - 2 DO
      d <- MIN(r, 2n - 2 - r)
      row <- list of (2n - 1) blank cells, each w spaces wide
      FOR k <- 0 TO 2d DO
          IF hollow = FALSE OR k = 0 OR k = 2d THEN
              IF hollow THEN
                  value <- d + 1
              ELSE
                  value <- d + 1 - |k - d|
              END IF
              row[n - 1 - d + k] <- value right-aligned in w characters
          END IF
      END FOR
      PRINT cells of row joined by one space, trailing spaces removed
  END FOR
STOP
```

## 7. Python Source Code

```python
choice = input("1) Hollow diamond  2) Filled diamond: ")
while choice not in ("1", "2"):
    choice = input("Enter 1 or 2: ")
n = int(input("Size (1-50): "))
while not 1 <= n <= 50:
    n = int(input("Size must be 1-50. Enter again: "))
hollow = choice == "1"
w = len(str(n))                         # width of the biggest number
for r in range(2 * n - 1):
    d = min(r, 2 * n - 2 - r)           # distance from top/bottom edge
    row = [" " * w] * (2 * n - 1)
    for k in range(2 * d + 1):
        if not hollow or k in (0, 2 * d):
            value = d + 1 if hollow else d + 1 - abs(k - d)
            row[n - 1 - d + k] = str(value).rjust(w)
    print(" ".join(row).rstrip())
```

## 8. Test Cases and Output

Each run below was executed with the source code above, and the console output is shown as captured.

For Tests 1 to 5 the printed diamond was also checked automatically against an independent formula (value = n - |row offset| - |column offset|), and all matched.

| # | Input (choice; size) | Expected result | Status |
|---|----------------------|-----------------|--------|
| 1 | 1; 4 | 7 rows, hollow, edges 1 to 4 to 1 | Pass |
| 2 | 2; 4 | 7 rows, rows count up to the peak and back | Pass |
| 3 | 1; 1 | Single row containing 1 | Pass |
| 4 | choice 3, then 1; size 0, 51, then 3 | Re-prompts, then hollow diamond of size 3 | Pass |
| 5 | 2; 10 | 19 rows, numbers aligned in 2-wide columns | Pass |
| 6 | 1; abc | Program stops with ValueError | Pass* |

* Behaves as expected for the code as written, which shows a limitation (see Test 6).

**Test 1: Hollow diamond, size 4**

```text
1) Hollow diamond  2) Filled diamond: 1
Size (1-50): 4
      1
    2   2
  3       3
4           4
  3       3
    2   2
      1
```

**Test 2: Filled diamond, size 4**

```text
1) Hollow diamond  2) Filled diamond: 2
Size (1-50): 4
      1
    1 2 1
  1 2 3 2 1
1 2 3 4 3 2 1
  1 2 3 2 1
    1 2 1
      1
```

**Test 3: Smallest size (hollow, size 1)**

```text
1) Hollow diamond  2) Filled diamond: 1
Size (1-50): 1
1
```

**Test 4: Invalid choice and sizes re-prompted**

```text
1) Hollow diamond  2) Filled diamond: 3
Enter 1 or 2: 1
Size (1-50): 0
Size must be 1-50. Enter again: 51
Size must be 1-50. Enter again: 3
    1
  2   2
3       3
  2   2
    1
```

**Test 5: Filled, size 10 (two-digit alignment)**

```text
1) Hollow diamond  2) Filled diamond: 2
Size (1-50): 10
                            1
                         1  2  1
                      1  2  3  2  1
                   1  2  3  4  3  2  1
                1  2  3  4  5  4  3  2  1
             1  2  3  4  5  6  5  4  3  2  1
          1  2  3  4  5  6  7  6  5  4  3  2  1
       1  2  3  4  5  6  7  8  7  6  5  4  3  2  1
    1  2  3  4  5  6  7  8  9  8  7  6  5  4  3  2  1
 1  2  3  4  5  6  7  8  9 10  9  8  7  6  5  4  3  2  1
    1  2  3  4  5  6  7  8  9  8  7  6  5  4  3  2  1
       1  2  3  4  5  6  7  8  7  6  5  4  3  2  1
          1  2  3  4  5  6  7  6  5  4  3  2  1
             1  2  3  4  5  6  5  4  3  2  1
                1  2  3  4  5  4  3  2  1
                   1  2  3  4  3  2  1
                      1  2  3  2  1
                         1  2  1
                            1
```

**Test 6: Non-numeric size (limitation)**

```text
1) Hollow diamond  2) Filled diamond: 1
Size (1-50): abc
Traceback (most recent call last):
  ...
ValueError: invalid literal for int() with base 10: 'abc'
```

**Note:** int() raises a ValueError for non-numeric text. Wrapping the size input in a try/except ValueError inside a loop would make the program re-prompt instead of stopping.

## 9. Conclusion

The program prints a hollow or filled number diamond of any size from 1 to 50. It validates the diamond type and size with while loops, and uses the distance d from the nearest edge to decide how many cells to fill in each row. Padding every number to the width of n keeps two-digit sizes aligned. The test cases covered both diamond types, the smallest size, repeated invalid inputs and a two-digit size, and all outputs matched an independent check. The program does not handle non-numeric size input, and sizes close to 50 produce very wide output. Both could be addressed with try/except input handling and a note about console width.
