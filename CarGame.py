command = ""
car_running = False

while True:
    command = input("> ").lower()
    if command == "start":
        if car_running:
            print("Car is already running!")
        else:
            car_running = True
            print("Car started...Ready to go!")
    elif command == "stop":
        if not car_running:
            print("Car is already stopped!")
        else:
            car_running = False
            print("Car stopped.")
    elif command == "help":
        print("""
start - to start the car
stop - to stop the car
quit - to exit
        """)
    elif command == "quit":
        break
    else:
        print("Sorry, I don't understand that.")

print("Goodbye!")