customer = Customer(name="John Doe", email="john.doe@example.com")
selected_movie = MovieSearchService().search_for_movie(customer)
seat_service = SeatService(theater_api)
available_seats = seat_service.get_available_seats()
print("Available seats:")
for seat in available_seats:
    if seat.reserve_seat(1):
        print(f"Seat 1 reserved.")
    else:
        print(f"Seat 1 is already reserved.")
ticket = Ticket(ticket_number=1, purchase_time=datetime.datetime.now(), price=10.99)
payment_gateway = PaymentGateway()
payment_gateway.add_processor(PaymentProcessor())
payment_gateway_service = PaymentGatewayService(payment_gateway)
applied_ticket = payment_gateway_service.process_payment(ticket)
print(f"Payment processed: {applied_ticket}")