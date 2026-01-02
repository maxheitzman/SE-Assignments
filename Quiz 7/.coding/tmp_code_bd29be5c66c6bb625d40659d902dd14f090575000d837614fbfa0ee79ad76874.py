from enum import Enum
from datetime import date, time
import random

def main():
    theater = Theater("Main Theater", 1000)
    system = System(theater)

    movie1 = Movie("Movie 1", Genre.ACTION)
    seat1 = Seat(101, SeatStatus.AVAILABLE)
    system.add_seat(seat1)

    showtime1 = Showtime(date.today(), time(12, 0), movie1)
    system.add_showtime(showtime1)

    customer1 = Customer("John Doe", "johndoe@example.com")
    system.customers.append(customer1)

    print("Search Movies:")
    for movie in system.movies:
        print(movie.title)

    print("\nView Showtimes:\")
    for showtime in system.shows:
        print(f"Date: {showtime.date}, Start Time: {showtime.start_time}")

    seat_to_hold = system.select_seat(customer1)
    system.hold_seat(customer1, seat_to_hold)

    ticket = Ticket(1, seat_to_hold, 10.0)
    payment = system.process_payment(customer1, ticket)
    print(f"Payment processed: Payment ID {payment.payment_id} - Amount {payment.amount}")

if __name__ == "__main__":
    main()
