# Matatu Fare Calculator

# Variables
app_name = "Matatu Fare Calculator"
version = 1.0
is_running = True

# List of routes
routes = [
    "Cbd-Thika",
    "Cbd-Saika",
    "Cbd-Ruiru",
    "Cbd-Kasarani",
    "Cbd-Ruai",
    "Cbd-Miango",
    "Cbd-Westlands",
    "Cbd-Kiambu"
]

# Dictionary of base fares
base_fares = {
    "Cbd-Thika": 50,
    "Cbd-Saika": 40,
    "Cbd-Ruiru": 60,
    "Cbd-Kasarani": 100,
    "Cbd-Ruai": 50,
    "Cbd-Miango": 100,
    "Cbd-Westlands": 50,
    "Cbd-Kiambu": 50
}

# Display routes
def display_routes(route_list):
    print("\nAvailable Routes:")
    for index, route in enumerate(route_list, start=1):
        print(f"{index}. {route}")
    print()

# Fare multiplier
def get_fare_multiplier(time_of_day):
    if time_of_day == "peak":
        return 1.5
    elif time_of_day == "off-peak":
        return 1.0
    elif time_of_day == "late-night":
        return 1.8
    else:
        return 1.0

# Discount function
def get_discount(passenger_type):
    if passenger_type == "student":
        return 0.2
    elif passenger_type == "senior":
        return 0.15
    elif passenger_type == "child":
        return 0.5
    else:
        return 0.0

# Calculate fare
def calculate_fare(base_fare, multiplier, discount):
    surged_fare = base_fare * multiplier
    final_fare = surged_fare * (1 - discount)
    return round(final_fare, 2)

# Main program
def main():
    print("Welcome to Matatu Fare Calculator 🚐")

    while True:
        display_routes(routes)

        try:
            choice = int(input("Pick a route number: "))
            if choice < 1 or choice > len(routes):
                print("Invalid choice, try again.")
                continue
        except ValueError:
            print("Please enter a valid number.")
            continue

        selected_route = routes[choice - 1]
        base_fare = base_fares[selected_route]

        print(f"\nYou selected: {selected_route}")
        print(f"Base fare: KES {base_fare}")

        # Time input
        time_input = input("Enter time (peak/off-peak/late-night): ").strip().lower()
        multiplier = get_fare_multiplier(time_input)

        # Passenger type
        passenger_input = input("Enter passenger type (regular/student/senior/child): ").strip().lower()
        discount = get_discount(passenger_input)

        # Final calculation
        final = calculate_fare(base_fare, multiplier, discount)

        print("\n" + "-" * 40)
        print(f"Route: {selected_route}")
        print(f"Base Fare: KES {base_fare}")
        print(f"Time: {time_input} (x{multiplier})")
        print(f"Passenger: {passenger_input} ({int(discount * 100)}% off)")
        print(f"TOTAL FARE: KES {final}")
        print("-" * 40)

        # Repeat
        again = input("Calculate another fare? (yes/no): ").strip().lower()
        if again != "yes":
            print("mtf!!!, get the fck out of the town!! ")
            break

# Run program
if __name__ == "__main__":
    main()