"""CinemaApp backend package.

This package provides the core domain models and services for:
- Movie catalog management
- Showtime scheduling
- Seat management and reservation status
- Ticket purchase and payment records
"""

from .movie import Movie
from .movie_service import MovieService
from .showtime import Showtime
from .showtime_service import ShowtimeService
from .seat import Seat
from .reservation import Reservation
from .reservation_service import ReservationService
from .ticket import Ticket
from .ticket_service import TicketService
from .payment import Payment
from .user import User, Admin
from .user_service import UserService
