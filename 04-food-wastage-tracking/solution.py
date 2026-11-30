days = int(input("Number of days: "))
limit = float(input("Acceptable wastage %: "))
prepared_total = served_total = 0
for i in range(1, days + 1):
    prepared = int(input(f"\nDay {i} meals prepared: "))
    served = int(input("Meals served: "))
    leftover = prepared - served
    wastage = leftover / prepared * 100
    prepared_total += prepared
    served_total += served
    print(f"Leftover: {leftover}, Wastage: {wastage:.2f}%")
    print("Status:", "Excessive food wastage!" if wastage > limit else "Acceptable wastage")
leftover_total = prepared_total - served_total
print("\n----- FINAL REPORT -----")
print("Total prepared:", prepared_total)
print("Total served:", served_total)
print("Total leftover:", leftover_total)
if prepared_total > 0:
    print(f"Overall wastage: {leftover_total / prepared_total * 100:.2f}%")
