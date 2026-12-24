cars = []
total_income = 0
free_cars = 0
max_fee = -1
max_plate = ""

DAILY_CAP = 150000
FREE_MINUTES = 15
FIRST_HOUR = 20000
NEXT_HOUR = 15000

while True:
    plate = input("Plate: ").strip()

    if plate.lower() == "end":
        break

    if plate == "":
        print("Plate cannot be empty. Try again.")
        continue

    try:
        minutes = int(input("Minutes parked: "))
    except ValueError:
        print("Please enter a valid integer.")
        continue

    if minutes <= 0:
        print("Minutes must be a positive number.")
        continue

    # Calculate parking fee
    if minutes <= FREE_MINUTES:
        fee = 0
        free_cars += 1
    else:
        hours = (minutes + 59) // 60
        fee = FIRST_HOUR + (hours - 1) * NEXT_HOUR

        if fee > DAILY_CAP:
            fee = DAILY_CAP

    # Save car information
    cars.append((plate, minutes, fee))

    # Update total income
    total_income += fee

    # Find maximum fee
    if fee > max_fee:
        max_fee = fee
        max_plate = plate


# Final report
if len(cars) == 0:
    print("No cars were recorded.")

else:
    print("\n--- Parking Report ---")

    print("Number of cars:", len(cars))
    print("Free cars:", free_cars)
    print("Total income:", total_income)

    print("Highest fee:", max_fee, "(", max_plate, ")")

    average_fee = total_income / len(cars)
    print("Average fee: {:.2f}".format(average_fee))