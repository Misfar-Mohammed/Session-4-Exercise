vehicle = input("Enter vehicle type (motorcycle/car/bus): ").lower()

hours = int(input("Enter number of hours parked: "))

fee = 0

if vehicle == "motorcycle":
    if hours <= 1:
        fee = 1
    else:
        fee = 1 + (hours - 1) * 0.5

elif vehicle == "car":
    if hours <= 1:
        fee = 2
    else:
        fee = 2 + (hours - 1) * 1

elif vehicle == "bus":
    if hours <= 1:
        fee = 3
    else:
        fee = 3 + (hours - 1) * 2

else:
    print("Invalid vehicle type!")
    fee = None

if fee is not None:
    print("\n--- Parking Fee ---")
    print("Vehicle Type:", vehicle)
    print("Hours Parked:", hours)
    print("Total Fee: IDR", fee)