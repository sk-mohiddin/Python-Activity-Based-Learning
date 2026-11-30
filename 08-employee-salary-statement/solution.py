name = input("Employee name: ")
emp_id = input("Employee ID: ")
basic = float(input("Basic salary: "))
allowances = float(input("Allowances: "))
ot_hours = float(input("Overtime hours: "))
ot_rate = float(input("Overtime rate per hour: "))
incentives = float(input("Incentives: "))
gross = basic + allowances + ot_hours * ot_rate + incentives
# Progressive tax: 0% up to 20000, 5% to 40000, 10% to 70000, 15% above
if gross <= 20000:
    tax = 0
elif gross <= 40000:
    tax = (gross - 20000) * 0.05
elif gross <= 70000:
    tax = 1000 + (gross - 40000) * 0.10
else:
    tax = 4000 + (gross - 70000) * 0.15
pf = basic * 0.12
net = gross - tax - pf
print("\n===== SALARY STATEMENT =====")
print(f"Employee : {name} (ID: {emp_id})")
print(f"Gross Salary : {gross:.2f}")
print(f"Income Tax   : {tax:.2f}")
print(f"PF Deduction : {pf:.2f}")
print(f"Net Salary   : {net:.2f}")
