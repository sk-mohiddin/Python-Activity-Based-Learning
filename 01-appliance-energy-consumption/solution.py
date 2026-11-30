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
