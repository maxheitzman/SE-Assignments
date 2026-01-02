import time
from enum import Enum

class SeatType(Enum):
    AVAILABLE = "Available"
    HELD = " Held"

class Seat:
    def __init__(self, seat_number):
        self.seat_number = seat_number
        self.seat_type = SeatType.AVAILABLE

    def select(self):
        if self.seat_type == SeatType.AVAILABLE:
            self.seat_type = SeatType.HELD
            return "Seat {} selected successfully.".format(self.seat_number)
        else:
            return "Seat not found or unavailable.".

class Showtime:
    def __init__(self, showtime_id, movie_name):
        self.showtime_id = showtime_id
        self.movie_name = movie_name

    def display_details(self):
        print("Showtime ID: {}").format(self.showtime_id)
        print("Movie Name: {}".format(self.movie_name))

class Movie:
    def __init__(self, movie_name):
        self.movie_name = movie_name

    def search_movie(self, showtimes):
        for i, showtime in enumerate(showtimes):
            if showtime.movie_name == self.movie_name:
                return "Movie '{}' found at showtime {}.".format(self.movie_name, i+1)
        return "Movie not found.".

class Theater:
    def __init__(self, theater_id):
        self.theater_id = theater_id

    def display_details(self):
        print("Theater ID: {}").format(self.theater_id)

class Customer:
    def __init__(self, customer_name):
        self.customer_name = customer_name
        self.cart = []

    def search_movie(self, movie_name):
        return Movie(movie_name).search_movie([Showtime(i, "Movie Name") for i in range(10)])

    def view_showtimes(self, showtime_id):
        for i, showtime in enumerate([Showtime(i, "Movie Name") for i in range(10)]):
            if str(i) == showtime_id:
                return "Showtime schedule: {} - {}.".format(i+1, showtime.movie_name)
        return "Showtime not found.".

    def select_seat(self, seat_number, theater_id):
        movie = Movie("Movie Name")
        for i, showtime in enumerate([Showtime(i, "Movie Name") for i in range(10)]):
            if str(i) == showtime_id:
                return Seat(seat_number).select()

    def hold_seat(self, seat_number):
        time.sleep(3)
        if Seat(seat_number).seat_type == SeatType.HELD:
            print("Seat already on hold.")
        else:
            Seat(seat_number).seat_type = SeatType.HELD
            print("Seat {} on hold.").format(seat_number)

    def process_payment(self, seat_number):
        return "Payment processed successfully."}

def main():
    customer_name = "John Doe"
    theater_id = 1

    customer = Customer(customer_name)
    movie_name = "Movie Name"

    print("Developer: Max Heitzman")

    showtimes = [Showtime(i, movie_name) for i in range(10)]
    movie_details = customer.search_movie(movie_name)

    if isinstance(movie_details, str):
        print(movie_details)
    else:
        print("Movie details found.")
        print(customer.view_showtimes("1"))

    seat_number = 1
    selected_seat = customer.select_seat(seat_number, theater_id)
    print(selected_seat)

    customer.hold_seat(seat_number)
    print(f"Seat {seat_number} on hold.")

    payment_status = customer.process_payment(seat_number)
    print(payment_status)

if __name__ == "__main__":
    main()