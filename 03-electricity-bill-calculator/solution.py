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
