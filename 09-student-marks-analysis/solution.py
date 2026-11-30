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
