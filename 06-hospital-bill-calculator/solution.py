name = input("Patient name: ")
pid = input("Patient ID: ")
age = int(input("Age: "))
total = 0
for item in ["Consultation", "Diagnostic", "Treatment"]:
    charge = float(input(f"{item} charges: "))
    while charge < 0:
        charge = float(input("Cannot be negative. Enter again: "))
    total += charge
# Concession: 15% for seniors, else 10% for bills of 10000+
if age >= 60:
    concession = total * 0.15
elif total >= 10000:
    concession = total * 0.10
else:
    concession = 0
final = total - concession
if final <= 5000:
    category = "Low"
elif final <= 20000:
    category = "Medium"
else:
    category = "High"
print("\n===== HOSPITAL BILL =====")
print(f"Patient : {name} (ID: {pid}), Age {age}")
print(f"Total        : {total:.2f}")
print(f"Concession   : {concession:.2f}")
print(f"Final Bill   : {final:.2f}")
print(f"Category     : {category} Billing Category")
