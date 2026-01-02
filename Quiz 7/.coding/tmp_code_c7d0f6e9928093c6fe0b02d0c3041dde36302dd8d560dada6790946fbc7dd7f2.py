class Movie:
    def __init__(self, id, title, genre, release_year):
        self.id = id
        self.title = title
        self.genre = genre
        self.release_year = release_year

class CinemaManager:
    def __init__(self, customer_id, movie_id):
        self.customer_id = customer_id
        self.movie_id = movie_id

class Seat:
    def __init__(self, seat_number, is_booked=False):
        self.seat_number = seat_number
        self.is_booked = is_booked

class Payment:
    def __init__(self, payment_date, amount):
        self.payment_date = payment_date
        self.amount = amount
def print_hello_world():
    print("Hello, World!")
print("Developer: Max Heitzman")
print_hello_world()