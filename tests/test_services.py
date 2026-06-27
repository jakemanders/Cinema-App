import unittest
import datetime
import unittest
from src.movie import Movie
from src.showtime import Showtime
from src.seat import Seat
from src.movie_service import MovieService
from src.showtime_service import ShowtimeService
from src.reservation_service import ReservationService
from src.ticket_service import TicketService


class CinemaAppServiceTests(unittest.TestCase):
    def setUp(self):
        self.movie_service = MovieService()
        self.showtime_service = ShowtimeService()
        self.reservation_service = ReservationService()
        self.ticket_service = TicketService()

        movie = Movie(
            movie_id=1,
            title="Test Movie",
            description="A demo movie.",
            age_rating="PG-13",
            duration_minutes=100,
            release_date="2026-01-01",
            genre="Action",
        )
        self.movie_service.add_movie(movie)

        seats = [Seat(f"A{i}") for i in range(1, 7)]
        self.showtime = Showtime(
            showtime_id=1,
            movie_id=1,
            theatre_number=1,
            start_time="2026-01-01 19:00",
            seats=seats,
        )
        self.showtime_service.add_showtime(self.showtime)

    def test_movie_listing(self):
        movies = self.movie_service.list_movies()
        self.assertEqual(len(movies), 1)
        self.assertEqual(movies[0].title, "Test Movie")

    def test_seat_selection_and_purchase_flow(self):
        reservation = self.reservation_service.create_reservation(1, self.showtime, "A1")
        self.assertEqual(reservation.seat_id, "A1")
        self.assertEqual(self.showtime.get_seat("A1").status, "on_hold")

        ticket, payment = self.ticket_service.purchase_ticket(1, self.showtime, "A1")
        self.assertEqual(ticket.seat_id, "A1")
        self.assertEqual(payment.ticket_id, ticket.ticket_id)
        self.assertEqual(self.showtime.get_seat("A1").status, "reserved")

    def test_list_tickets_for_user(self):
        self.showtime.get_seat("A2").mark_on_hold()
        self.ticket_service.purchase_ticket(1, self.showtime, "A2")
        tickets = self.ticket_service.list_tickets_for_user(1)
        self.assertEqual(len(tickets), 1)
        self.assertEqual(tickets[0].seat_id, "A2")

    def test_showtime_list_for_date(self):
        showtimes = self.showtime_service.list_showtimes_for_date(1, "2026-01-01")
        self.assertEqual(len(showtimes), 1)
        self.assertEqual(showtimes[0].showtime_id, 1)

    def test_remove_past_showtimes(self):
        expired_showtime = Showtime(
            showtime_id=2,
            movie_id=1,
            theatre_number=1,
            start_time="2025-01-01 18:00",
            seats=[Seat("A1")],
        )
        self.showtime_service.add_showtime(expired_showtime)
        removed_count = self.showtime_service.remove_past_showtimes(now=datetime.datetime(2026, 1, 1, 0, 0))
        self.assertEqual(removed_count, 1)
        self.assertIsNone(self.showtime_service.get_showtime(2))

    def test_showtime_seating_chart(self):
        chart = self.showtime_service.display_seating_chart(1)
        self.assertIn("A1", chart)
        self.assertEqual(chart["A1"], "available")


if __name__ == "__main__":
    unittest.main()
