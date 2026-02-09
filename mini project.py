PARKING_FILE = "parking_history.txt"

# Vehicle Entry
def vehicle_entry():
    try:
        vehicle_no = input("Enter vehicle number: ")
        entry_time = int(input("Enter entry time (hour in 24hr format): "))

        with open(PARKING_FILE, "a", encoding="utf-8") as file:
            file.write(f"ENTRY - {vehicle_no} - Time: {entry_time}\n")

        print("Vehicle entered successfully")

    except ValueError:
        print("Invalid input! Entry time must be a number (hour in 24hr format).")
    except Exception as e:
        print("Unexpected error during entry:", e)


# Vehicle Exit
def vehicle_exit():
    try:
        vehicle_no = input("Enter vehicle number: ")
        entry_time = int(input("Re-enter entry time (hour in 24hr format): "))
        exit_time = int(input("Enter exit time (hour in 24hr format): "))

        if exit_time < entry_time:
            print("Exit time cannot be earlier than entry time!")
            return

        hours = exit_time - entry_time

        # Calculate parking fee
        if hours <= 1:
            fee = 20
        else:
            fee = 20 + (hours - 1) * 10

        with open(PARKING_FILE, "a", encoding="utf-8") as file:
            file.write(f"EXIT - {vehicle_no} - Hours: {hours} - Fee: ₹{fee}\n")

        print(f"Vehicle exited successfully. Parking Fee: ₹{fee}")

    except ValueError:
        print("Invalid input! Entry and exit times must be numbers (hour in 24hr format).")
    except Exception as e:
        print("Unexpected error during exit:", e)


# Main Menu
while True:
    print("\n--- Parking Lot System ---")
    print("1. Vehicle Entry")
    print("2. Vehicle Exit")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        vehicle_entry()
    elif choice == "2":
        vehicle_exit()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice! Please enter 1, 2, or 3.")