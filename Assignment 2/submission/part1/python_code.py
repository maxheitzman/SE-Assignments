print("Developer: Max Heitzman")

from datetime import datetime, timedelta
import random

class Customer:
    def __init__(self, customer_id, name, email):
        self.customer_id = customer_id
        self.name = name
        self.email = email

class Movie:
    def __init__(self, movie_id, title, duration):
        self.movie_id = movie_id
        self.title = title
        self.duration = duration

class Theater:
    def __init__(self, theater_id, name, capacity):
        self.theater_id = theater_id
        self.name = name
        self.capacity = capacity

class Showtime:
    def __init__(self, showtime_id, movie, theater, start_time):
        self.showtime_id = showtime_id
        self.movie = movie
        self.theater = theater
        self.start_time = start_time
        self.seats = []
        for i in range(1, theater.capacity + 1):
            self.seats.append(Seat(i, self))

class Seat:
    def __init__(self, seat_number, showtime):
        self.seat_number = seat_number
        self.showtime = showtime
        self.status = "Available"  # Available, OnHold, Booked
        self.hold_expiry = None

class Ticket:
    def __init__(self, ticket_id, customer, showtime, seat):
        self.ticket_id = ticket_id
        self.customer = customer
        self.showtime = showtime
        self.seat = seat
        self.purchase_time = datetime.now()

class Payment:
    def __init__(self, payment_id, amount, method):
        self.payment_id = payment_id
        self.amount = amount
        self.method = method
        self.status = "Pending"

class System:
    def __init__(self):
        self.movies = []
        self.theaters = []
        self.showtimes = []
        self.tickets = []
        self.payments = []
    
    def search_movie(self, title):
        """Search for a movie by title"""
        results = [m for m in self.movies if title.lower() in m.title.lower()]
        return results
    
    def view_showtimes(self, movie):
        """View available showtimes for a movie"""
        return [s for s in self.showtimes if s.movie == movie]
    
    def select_seat(self, showtime, seat_number):
        """Select a seat for a showtime"""
        for seat in showtime.seats:
            if seat.seat_number == seat_number and seat.status == "Available":
                return seat
        return None
    
    def hold_seat(self, seat, hold_duration_minutes=5):
        """Put a seat on hold for a limited time"""
        if seat.status == "Available":
            seat.status = "OnHold"
            seat.hold_expiry = datetime.now() + timedelta(minutes=hold_duration_minutes)
            return True
        return False
    
    def process_payment(self, ticket, payment_method):
        """Process payment for a ticket"""
        amount = 10.00  # Fixed price
        payment = Payment(len(self.payments) + 1, amount, payment_method)
        
        # Simulate payment processing
        if random.random() > 0.1:  # 90% success rate
            payment.status = "Success"
            ticket.seat.status = "Booked"
            self.payments.append(payment)
            return payment
        else:
            payment.status = "Failed"
            ticket.seat.status = "Available"
            return payment
    
    def check_payment(self, ticket):
        """Check if payment was successful for a ticket"""
        for payment in self.payments:
            if payment.status == "Success":
                return True
        return False

# Demonstration
if __name__ == "__main__":
    system = System()
    
    # Create sample data
    movie1 = Movie(1, "Inception", 148)
    theater1 = Theater(1, "Cinema 1", 100)
    system.movies.append(movie1)
    system.theaters.append(theater1)
    
    showtime1 = Showtime(1, movie1, theater1, datetime(2025, 11, 5, 19, 0))
    system.showtimes.append(showtime1)
    
    customer1 = Customer(1, "John Doe", "john@example.com")
    
    # Booking flow
    print("\n=== Online Movie Ticket Booking System ===")
    print(f"\nSearching for: {movie1.title}")
    results = system.search_movie("Inception")
    print(f"Found: {results[0].title}")
    
    print(f"\nViewing showtimes for {movie1.title}")
    showtimes = system.view_showtimes(movie1)
    print(f"Showtime: {showtimes[0].start_time.strftime('%Y-%m-%d %H:%M')}")
    
    print("\nSelecting seat...")
    seat = system.select_seat(showtime1, 15)
    if seat:
        print(f"Seat {seat.seat_number} selected")
        
        print("\nHolding seat...")
        if system.hold_seat(seat):
            print(f"Seat {seat.seat_number} on hold")
            
            ticket = Ticket(1, customer1, showtime1, seat)
            print("\nProcessing payment...")
            payment = system.process_payment(ticket, "Credit Card")
            
            if payment.status == "Success":
                print(f"Payment successful! Ticket booked for seat {seat.seat_number}")
                system.tickets.append(ticket)
            else:
                print("Payment failed. Seat released.")
        else:
            print("Could not hold seat")
    else:
        print("Seat not available")

