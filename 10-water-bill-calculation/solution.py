n = int(input("Number of households: "))
highest = 0
highest_house = 0
for i in range(1, n + 1):
    units = int(input(f"\nHousehold {i} water consumption: "))
    # Slabs: Rs.2 up to 100, Rs.4 up to 200, Rs.6 above
    if units <= 100:
        bill = units * 2
    elif units <= 200:
        bill = 200 + (units - 100) * 4
    else:
        bill = 600 + (units - 200) * 6
    bill += 50                          # fixed charge
    if units > 250:
        bill += 100                     # penalty
        print("Excessive usage! Penalty added.")
    print("Water bill: Rs.", bill)
    if units > highest:
        highest = units
        highest_house = i
print(f"\nHighest consumption: {highest} units (Household {highest_house})")
if highest > 250:
    print("Status: Excessive water usage detected")
else:
    print("Status: Consumption within limit")
