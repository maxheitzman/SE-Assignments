@startuml
class Customer {
  - name : String
  - email : String
}

class Movie {
  - title : String
  - rating : Integer
  - genre : String
}

class Theater {
  - id : Integer
  - name : String
  - capacity : Integer
}

class Showtime {
  - id : Integer
  - movie : Movie
  - theater : Theater
  - time : Time
}

class Seat {
  - id : Integer
  - seatNumber : Integer
  - showtime : Showtime
  - isAvailable : Boolean
}

class Ticket {
  - id : Integer
  - seat : Seat
  - paymentMethod : String
  - price : Double
}

class Payment {
  - id : Integer
  - amount : Double
  - method : String
}

class System {
  - database : Database
  - paymentGateway : PaymentGateway
}

class Database {
  - movies : List<Movie>
  - theaters : List<Theater>
  - showtimes : List<Showtime>
  - seats : List<Seat>
  - tickets : List<Ticket>
  - payments : List<Payment>
}

class PaymentGateway {
  - paymentMethods : List<String>
}

Customer --* Order
Order --* Ticket
Ticket --* Payment
Payment --* System

Theater --* Showtime
Showtime --* Seat
Seat --* Ticket
Movie --* Showtime
System --* Database
Database --* Movies
Database --* Theaters
Database --* Showtimes
Database --* Seats
Database --* Tickets
Database --* Payments
@enduml