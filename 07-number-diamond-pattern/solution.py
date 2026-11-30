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
