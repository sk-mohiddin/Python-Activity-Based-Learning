# Fuel Cost Planner

*Python Lab Report*

## 1. Problem Statement

Write a program that helps choose the best vehicle for a journey. For a given journey distance and reserve fuel percentage, the program reads the details of several vehicles (name, mileage, fuel price, tank capacity and available fuel). For each vehicle it calculates the fuel needed, the fuel needed including the reserve, and the cost, and decides whether the vehicle can make the journey. Finally, it reports the feasible vehicle with the lowest cost.

## 2. Objectives

- To use a for loop with range() to process several records.

- To find the minimum using the “best so far” pattern, starting from float("inf").

- To combine conditions using and and to store a True/False result in a variable.

- To use a conditional expression and formatted output to display results.

- To handle the case where no valid choice exists.

## 3. Assumptions

- Distance is in km, mileage in km per litre, fuel price in rupees per litre, and tank capacity and available fuel in litres.

- The reserve is a percentage of the fuel required for the journey.

- All numeric inputs are valid, with mileage greater than 0; the number of vehicles is a whole number (0 or more); vehicle names are not empty.

- Fuel needed = distance / mileage, and fuel needed with reserve = fuel needed × (1 + reserve / 100).

- Cost = fuel needed × price. The reserve fuel is not charged, since it is only kept as a safety margin.

- A vehicle is feasible only if the fuel with reserve is less than or equal to both the tank capacity and the available fuel.

- The best vehicle is the feasible one with the lowest cost. If two vehicles have the same cost, the one entered first is kept.

## 4. Algorithm

1. Start.
2. Read distance, reserve and the number of vehicles n.
3. Set best_cost to infinity and best_vehicle to an empty string.
4. For each vehicle i from 1 to n: read name, mileage, price, tank and available fuel.
5. Calculate fuel = distance / mileage, total_fuel = fuel × (1 + reserve / 100) and cost = fuel × price.
6. Display fuel, total fuel and cost. The vehicle is feasible if total_fuel ≤ tank and total_fuel ≤ available; display “Feasible” or “Not feasible”.
7. If the vehicle is feasible and cost < best_cost, set best_cost = cost and best_vehicle = name.
8. After the loop, if best_vehicle is not empty, display the best vehicle and its cost; otherwise display that no vehicle is feasible.
9. Stop.

## 5. Flowchart

![Flowchart](flowchart.png)

## 6. Pseudocode

```text
START
  READ distance, reserve, n
  best_cost ← infinity
  best_vehicle ← ""
  FOR i ← 1 TO n
      READ name, mileage, price, tank, available
      fuel ← distance / mileage
      total_fuel ← fuel × (1 + reserve / 100)
      cost ← fuel × price
      feasible ← (total_fuel ≤ tank) AND (total_fuel ≤ available)
      PRINT fuel, total_fuel, cost
      IF feasible THEN PRINT "Feasible"
      ELSE PRINT "Not feasible"
      ENDIF
      IF feasible AND cost < best_cost THEN
          best_cost ← cost
          best_vehicle ← name
      ENDIF
  ENDFOR
  IF best_vehicle is not empty THEN
      PRINT best_vehicle, best_cost
  ELSE
      PRINT "No vehicle is feasible for this journey"
  ENDIF
END
```

## 7. Python Source Code

```python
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
```

## 8. Test Cases and Output

Inputs are written as: distance, reserve %, number of vehicles, then each vehicle as name (mileage, price per litre, tank, available fuel).

| # | Inputs | Purpose | Expected result |
|---|--------|---------|-----------------|
| 1 | 300 km, 10% reserve, 3 vehicle(s): Car (15, 100, 40, 30); Bike (40, 100, 10, 10); Truck (8, 90, 60, 50) | All vehicles feasible; the lowest cost wins | All feasible; best is Bike (Rs.750.00) |
| 2 | 500 km, 20% reserve, 2 vehicle(s): Scooter (50, 100, 8, 20); Car (25, 100, 40, 40) | Cheapest vehicle rejected: fuel with reserve exceeds tank capacity | Scooter needs 12.00 l > tank 8 l, not feasible; best is Car (Rs.2000.00) |
| 3 | 200 km, 10% reserve, 2 vehicle(s): Van (10, 95, 50, 15); Car (20, 100, 30, 30) | Vehicle rejected: fuel needed exceeds available fuel | Van needs 22.00 l > available 15 l, not feasible; best is Car (Rs.1000.00) |
| 4 | 400 km, 25% reserve, 2 vehicle(s): TruckA (10, 100, 30, 40); TruckB (20, 100, 30, 20) | No vehicle feasible (one fails on tank, the other on available fuel) | Both not feasible; "No vehicle is feasible for this journey." |
| 5 | 200 km, 25% reserve, 1 vehicle(s): Car (10, 100, 25, 25) | Boundary: fuel with reserve exactly equals tank and available fuel | Needs exactly 25.00 l, so Feasible; best is Car (Rs.2000.00) |
| 6 | 100 km, 0% reserve, 2 vehicle(s): Alpha (20, 100, 20, 20); Beta (10, 50, 20, 20) | Tie: both vehicles cost the same, so the first one is kept | Both cost Rs.500.00; best is Alpha |
| 7 | 100 km, 10% reserve, 0 vehicle(s) | Zero vehicles: the loop does not run | "No vehicle is feasible for this journey." |

**Test Case 1: Output**

```text
Journey distance (km): 300
Reserve fuel %: 10
Number of vehicles: 3

Vehicle 1 name: Car
Mileage (km/l): 15
Fuel price per litre: 100
Tank capacity (l): 40
Available fuel (l): 30
Fuel: 20.00 l, with reserve: 22.00 l, cost: Rs.2000.00
Status: Feasible

Vehicle 2 name: Bike
Mileage (km/l): 40
Fuel price per litre: 100
Tank capacity (l): 10
Available fuel (l): 10
Fuel: 7.50 l, with reserve: 8.25 l, cost: Rs.750.00
Status: Feasible

Vehicle 3 name: Truck
Mileage (km/l): 8
Fuel price per litre: 90
Tank capacity (l): 60
Available fuel (l): 50
Fuel: 37.50 l, with reserve: 41.25 l, cost: Rs.3375.00
Status: Feasible

Best vehicle: Bike (Rs.750.00)
```

*All vehicles feasible; the lowest cost wins.*

**Test Case 2: Output**

```text
Journey distance (km): 500
Reserve fuel %: 20
Number of vehicles: 2

Vehicle 1 name: Scooter
Mileage (km/l): 50
Fuel price per litre: 100
Tank capacity (l): 8
Available fuel (l): 20
Fuel: 10.00 l, with reserve: 12.00 l, cost: Rs.1000.00
Status: Not feasible

Vehicle 2 name: Car
Mileage (km/l): 25
Fuel price per litre: 100
Tank capacity (l): 40
Available fuel (l): 40
Fuel: 20.00 l, with reserve: 24.00 l, cost: Rs.2000.00
Status: Feasible

Best vehicle: Car (Rs.2000.00)
```

*Cheapest vehicle rejected: fuel with reserve exceeds tank capacity.*

**Test Case 3: Output**

```text
Journey distance (km): 200
Reserve fuel %: 10
Number of vehicles: 2

Vehicle 1 name: Van
Mileage (km/l): 10
Fuel price per litre: 95
Tank capacity (l): 50
Available fuel (l): 15
Fuel: 20.00 l, with reserve: 22.00 l, cost: Rs.1900.00
Status: Not feasible

Vehicle 2 name: Car
Mileage (km/l): 20
Fuel price per litre: 100
Tank capacity (l): 30
Available fuel (l): 30
Fuel: 10.00 l, with reserve: 11.00 l, cost: Rs.1000.00
Status: Feasible

Best vehicle: Car (Rs.1000.00)
```

*Vehicle rejected: fuel needed exceeds available fuel.*

**Test Case 4: Output**

```text
Journey distance (km): 400
Reserve fuel %: 25
Number of vehicles: 2

Vehicle 1 name: TruckA
Mileage (km/l): 10
Fuel price per litre: 100
Tank capacity (l): 30
Available fuel (l): 40
Fuel: 40.00 l, with reserve: 50.00 l, cost: Rs.4000.00
Status: Not feasible

Vehicle 2 name: TruckB
Mileage (km/l): 20
Fuel price per litre: 100
Tank capacity (l): 30
Available fuel (l): 20
Fuel: 20.00 l, with reserve: 25.00 l, cost: Rs.2000.00
Status: Not feasible

No vehicle is feasible for this journey.
```

*No vehicle feasible (one fails on tank, the other on available fuel).*

**Test Case 5: Output**

```text
Journey distance (km): 200
Reserve fuel %: 25
Number of vehicles: 1

Vehicle 1 name: Car
Mileage (km/l): 10
Fuel price per litre: 100
Tank capacity (l): 25
Available fuel (l): 25
Fuel: 20.00 l, with reserve: 25.00 l, cost: Rs.2000.00
Status: Feasible

Best vehicle: Car (Rs.2000.00)
```

*Boundary: fuel with reserve exactly equals tank and available fuel.*

**Test Case 6: Output**

```text
Journey distance (km): 100
Reserve fuel %: 0
Number of vehicles: 2

Vehicle 1 name: Alpha
Mileage (km/l): 20
Fuel price per litre: 100
Tank capacity (l): 20
Available fuel (l): 20
Fuel: 5.00 l, with reserve: 5.00 l, cost: Rs.500.00
Status: Feasible

Vehicle 2 name: Beta
Mileage (km/l): 10
Fuel price per litre: 50
Tank capacity (l): 20
Available fuel (l): 20
Fuel: 10.00 l, with reserve: 10.00 l, cost: Rs.500.00
Status: Feasible

Best vehicle: Alpha (Rs.500.00)
```

*Tie: both vehicles cost the same, so the first one is kept.*

**Test Case 7: Output**

```text
Journey distance (km): 100
Reserve fuel %: 10
Number of vehicles: 0

No vehicle is feasible for this journey.
```

*Zero vehicles: the loop does not run.*

## 9. Conclusion

The program evaluates each vehicle by its fuel need, reserve requirement and cost, rejects vehicles whose tank or available fuel is too small, and selects the cheapest feasible one using the “best so far” pattern. The test cases, which cover rejection by tank capacity and by available fuel, exact boundary values, equal costs, no feasible vehicle and zero vehicles, show that every branch works correctly. The program could be improved by rejecting a mileage of 0 (which would cause a division by zero) and other invalid input, by charging the reserve fuel in the cost if required, and by reporting the cost per kilometre.
