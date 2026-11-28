
from classes import Bus

# Create Bus object
bus = Bus("AP39", 20)

# Load previous booking data
bus.load_data()

while True:

    print("\n====== BUS TICKET BOOKING SYSTEM ======")
    print("1. Display Available Seats")
    print("2. Book Ticket")
    print("3. Cancel Ticket")
    print("4. View All Bookings")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        bus.display_seats()

    elif choice == "2":

        name = input("Enter passenger name: ")

        try:
            seat = int(input("Enter seat number: "))
            bus.book_ticket(name, seat)

        except ValueError:
            print("Please enter a valid seat number.")

    elif choice == "3":

        try:
            seat = int(input("Enter seat number to cancel: "))
            bus.cancel_ticket(seat)

        except ValueError:
            print("Please enter a valid seat number.")

    elif choice == "4":

        bus.display_bookings()

    elif choice == "5":

        bus.save_data()

        print("Thank you for using Bus Ticket Booking System!")
        break

    else:

        print("Invalid choice! Please try again.")
