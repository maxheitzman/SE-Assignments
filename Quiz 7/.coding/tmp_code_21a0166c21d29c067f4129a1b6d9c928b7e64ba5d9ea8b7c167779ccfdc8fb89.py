class Movie:
    def __init__(self, name):
        self.name = name
        self.showtimes = []

class Theater:
    def __init__(self, name):
        self.name = name
        self.seats = {}

class Showtime:
    def __init__(self, time, theater):
        self.time = time
        self.theater = theater
        self.seats = []

class Seat:
    def __init__(self, row, column):
        self.row = row
        self.column = column

class Customer:
    def __init__(self, name):
        self.name = name
        self.showtime_id = None
        self.seat_id = None

class Ticket:
    def __init__(self, customer, showtime, seat):
        self.customer = customer
        self.showtime = showtime
        self.seat = seat

class Payment:
    def __init__(self, amount):
        self.amount = amount

class System:
    def __init__(self):
        self.movies = {}
        self.theaters = {}
        self.showtimes = []
        self.customers = {}

    def search_movie(self, movie_name):
        return f"Movie Details: {movie_name}" 

    def view_showtimes(self, showtime_id):
        for showtime in self.showtimes:
            if showtime.id == showtime_id:
                return f"Showtime Schedule: {showtime.time}" 
        return "No showtime found"
 
    def select_seat(self, seat_id):
        for theater in self.theaters.values(): 
            for showtime in theater.seats: 
                for seat in showtime.seats: 
                    if seat.id == seat_id:
                        return f"Seat Map: Row {seat.row}, Column {seat.column}" 
        return "No seat found"
 
    def hold_seat(self, seat_id):
        for theater in self.theaters.values(): 
            for showtime in theater.seats: 
                for seat in showtime.seats: 
                    if seat.id == seat_id:
                        return f"Seat Confirmation: Row {seat.row}, Column {seat.column}" 
        return "No seat found"
 
    def process_payment(self, amount):
        payment = Payment(amount) 
        return f"Payment Processing: ${payment.amount}" 

    def display_payment_success(self): 
        print("Payment Success")
 
def main():
    system = System() 
 
    # Create movie 
    movie1 = Movie("Movie 1") 
    system.movies[movie1.name] = movie1 
 
    # Create theater 
    theater1 = Theater("Theater 1") 
    system.theaters[theater1.name] = theater1 
 
    # Create showtime 
    showtime1 = Showtime("10:00 AM", theater1) 
    system.showtimes.append(showtime1) 
 
    # Add seats to showtime 
    for i in range(10):
        seat1 = Seat(i+1, 1) 
        showtime1.seats.append(seat1) 
 
    # Create customer 
    customer1 = Customer("Customer 1") 
    system.customers[customer1.name] = customer1 
 
    # Search movie 
    print(system.search_movie("Movie 1"))
 
    # View showtimes 
    print(system.view_showtimes(1))
 
    # Select seat 
    print(system.select_seat(1))
 
    # Hold seat (5 minutes) 
    time.sleep(300)  # Simulate 5-minute delay 
    print(system.hold_seat(1))
 
    # Process payment 
    amount = 100
    print(system.process_payment(amount))
    system.display_payment_success() 
 
if __name__ == "__main__":
    main()
