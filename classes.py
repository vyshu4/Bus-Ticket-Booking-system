
class Bus:

    def __init__(self, bus_number, total_seats):
        self.bus_number = bus_number
        self.total_seats = total_seats
        self.seats = list(range(1, total_seats + 1))
        self.bookings = {}

    def display_seats(self):
        print("Available seats:", self.seats)

    def book_ticket(self, name, seat):
        if seat in self.seats:
            self.seats.remove(seat)
            self.bookings[seat] = name
            print("Ticket booked successfully!")
            self.save_data()
        else:
            print("Seat not available!")

    def cancel_ticket(self, seat):
        if seat in self.bookings:
            name = self.bookings.pop(seat)
            self.seats.append(seat)
            self.seats.sort()
            print("Ticket cancelled for:", name)
            self.save_data()
        else:
            print("Booking not found!")

    def display_bookings(self):
        print("Bookings:", self.bookings)

    def save_data(self):
        with open("data.txt", "w") as file:
            for seat, name in self.bookings.items():
                file.write(f"{seat},{name}\n")

    def load_data(self):
        try:
            with open("data.txt", "r") as file:
                for line in file:
                    seat, name = line.strip().split(",", 1)
                    seat = int(seat)
                    if 1 <= seat <= self.total_seats:
                        self.bookings[seat] = name

            self.seats = [
                s for s in range(1, self.total_seats + 1)
                if s not in self.bookings
            ]

            print("Data loaded successfully!")

        except FileNotFoundError:
            print("No previous data found!")
