distance = float(input("Journey distance (km): "))
reserve = float(input("Reserve fuel %: "))
n = int(input("Number of vehicles: "))
best_cost = float("inf")
best_vehicle = ""
for i in range(1, n + 1):
    name = input(f"\nVehicle {i} name: ")
    mileage = float(input("Mileage (km/l): "))
    price = float(input("Fuel price per litre: "))
    tank = float(input("Tank capacity (l): "))
    available = float(input("Available fuel (l): "))
    fuel = distance / mileage
    total_fuel = fuel * (1 + reserve / 100)
    cost = fuel * price
    feasible = total_fuel <= tank and total_fuel <= available
    print(f"Fuel: {fuel:.2f} l, with reserve: {total_fuel:.2f} l, cost: Rs.{cost:.2f}")
    print("Status:", "Feasible" if feasible else "Not feasible")
    if feasible and cost < best_cost:
        best_cost = cost
        best_vehicle = name
if best_vehicle:
    print(f"\nBest vehicle: {best_vehicle} (Rs.{best_cost:.2f})")
else:
    print("\nNo vehicle is feasible for this journey.")
