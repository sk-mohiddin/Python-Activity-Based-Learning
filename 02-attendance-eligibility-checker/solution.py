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
