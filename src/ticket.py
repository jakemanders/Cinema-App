from datetime import datetime


class Ticket:
    """
    Represents a purchased ticket/booking for a specific seat and showtime.
    """

    # Constructor for a Ticket object.
    def __init__(
        self,
        ticket_id: int,
        user_id: int,
        showtime_id: int,
        seat_id: str,
        purchase_time: str | None = None,
    ) -> None:

        # IDs that connect the ticket to user, showtime, seat
        self.ticket_id = ticket_id
        self.user_id = user_id
        self.showtime_id = showtime_id
        self.seat_id = seat_id

        # Store the time of purchase (timestamp)
        # If not provided, default to "now"
        self.purchase_time = (
            purchase_time or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )

    # Convert ticket fields into a dictionary
    def to_dict(self) -> dict:
        return {
            "ticket_id": self.ticket_id,
            "user_id": self.user_id,
            "showtime_id": self.showtime_id,
            "seat_id": self.seat_id,
            "purchase_time": self.purchase_time,
        }
