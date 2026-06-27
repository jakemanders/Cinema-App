from datetime import datetime


class Reservation:
    """
    Represents a temporary reservation (seat on hold before full payment)
    """

    # Constructor for a Reservation object.
    def __init__(
        self,
        reservation_id: int,
        user_id: int,
        showtime_id: int,
        seat_id: str,
        hold_start_time: str | None = None,
    ) -> None:

        # IDs that connect this reservation to a user, showtime, seat
        self.reservation_id = reservation_id
        self.user_id = user_id
        self.showtime_id = showtime_id
        self.seat_id = seat_id

        # When the hold started (used for 5-minute expiration)
        self.hold_start_time = (
            hold_start_time or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )

    # Convert reservation fields into a dictionary
    def to_dict(self) -> dict:
        return {
            "reservation_id": self.reservation_id,
            "user_id": self.user_id,
            "showtime_id": self.showtime_id,
            "seat_id": self.seat_id,
            "hold_start_time": self.hold_start_time,
        }
