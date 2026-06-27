from typing import List
from .seat import Seat


class Showtime:
    """
    Represents a specific showtime for a movie in a particular theatre.

    """

    #Constructor for a Showtime object.
    def __init__(
        self,
        showtime_id: int,
        movie_id: int,
        theatre_number: int,
        start_time: str,
        seats: List[Seat] | None = None,
    ) -> None:


        self.showtime_id = showtime_id
        self.movie_id = movie_id
        self.theatre_number = theatre_number
        self.start_time = start_time

        # List of Seat objects for this showtime.
        # Each Seat tracks its own status (available/on_hold/reserved).
        self.seats: List[Seat] = seats or []

    #Find and return a specific Seat object by its seat_id.
    def get_seat(self, seat_id: str) -> Seat | None:

        for seat in self.seats:
            if seat.seat_id == seat_id:
                return seat
        return None

    #Return a list of Seat objects that are currently available.
    def get_available_seats(self) -> List[Seat]:

        return [seat for seat in self.seats if seat.is_available()]

    #Convert this showtime's basic info into a dictionary.
    def to_dict(self) -> dict:
        return {
            "showtime_id": self.showtime_id,
            "movie_id": self.movie_id,
            "theatre_number": self.theatre_number,
            "start_time": self.start_time,
            "total_seats": len(self.seats),
            "available_seats": len(self.get_available_seats()),
        }

    def to_persistence_dict(self) -> dict[str, object]:
        return {
            "showtime_id": self.showtime_id,
            "movie_id": self.movie_id,
            "theatre_number": self.theatre_number,
            "start_time": self.start_time,
            "seats": [seat.to_dict() for seat in self.seats],
        }

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> "Showtime":
        seat_dicts = data.get("seats", [])
        seats = [Seat.from_dict(seat_data) for seat_data in seat_dicts]
        return cls(
            showtime_id=int(data["showtime_id"]),
            movie_id=int(data["movie_id"]),
            theatre_number=int(data["theatre_number"]),
            start_time=str(data["start_time"]),
            seats=seats,
        )
