from mts.seat import Seat
from mts.showtime import Showtime
from mts.movie import Movie

from mts.movie_service import MovieService
from mts.showtime_service import ShowtimeService
from mts.reservation_service import ReservationService
from mts.ticket_service import TicketService


# --- SETUP --------------------------------------------------
seats = [Seat(f"A{i}") for i in range(1, 6)]
showtime = Showtime(
    showtime_id=1,
    movie_id=1,
    theatre_number=3,
    start_time="2025-01-01 19:00",
    seats=seats
)

movie = Movie(
    movie_id=1,
    title="Test Movie",
    description="Example",
    age_rating="PG-13",
    duration_minutes=120,
    release_date="2025-01-01",
    genre="Action"
)

ms = MovieService()
ss = ShowtimeService()
rs = ReservationService()
ts = TicketService()

ms.add_movie(movie)
ss.add_showtime(showtime)

# --- TEST 1: List movies ------------------------------------
print("MOVIES:", [m.title for m in ms.list_movies()])

# --- TEST 2: Show seating chart -----------------------------
print("SEATS BEFORE:", ss.display_seating_chart(1))

# --- TEST 3: Reserve seat -----------------------------------
reservation = rs.create_reservation(user_id=10, showtime=showtime, seat_id="A1")
print("RESERVATION CREATED:", reservation.to_dict())

print("SEATS AFTER HOLD:", ss.display_seating_chart(1))

# --- TEST 4: Purchase ticket --------------------------------
ticket, payment = ts.purchase_ticket(user_id=10, showtime=showtime, seat_id="A1")
print("TICKET:", ticket.to_dict())
print("PAYMENT:", payment.to_dict())

print("SEATS AFTER PURCHASE:", ss.display_seating_chart(1))
