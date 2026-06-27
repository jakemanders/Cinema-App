class Seat:
    """
    Represents a single seat in a theatre (for example, 'A3' or 'C10').

    """

    def __init__(self, seat_id: str, is_handicap: bool = False) -> None:
        """
        Constructor for a Seat object.

        Parameters:
            seat_id (str): The ID of the seat like (A10, B11)
            is_handicap (bool): True if this is a handicap-accessible seat.
        """

        self.seat_id = seat_id
        self.is_handicap = is_handicap
        self.status = "available"
        """ 
        #   "available"  - seat is free and selectable
        #   "on_hold"    - temporarily held while a user is checking out
        #   "reserved"   - no longer available
        """

    def is_available(self) -> bool:
        """
        Check if the seat is currently available.

        """
        return self.status == "available"

    def mark_on_hold(self) -> None:
        """
        Mark this seat as 'on_hold'.

      
        """
        self.status = "on_hold"

    def mark_reserved(self) -> None:
        """
        Mark this seat as 'reserved'.

        """
        self.status = "reserved"

    def mark_available(self) -> None:
        """
        Mark this seat as 'available' again.

        """
        self.status = "available"

    def to_dict(self) -> dict[str, str | bool]:
        return {
            "seat_id": self.seat_id,
            "is_handicap": self.is_handicap,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data: dict[str, str | bool]) -> "Seat":
        seat = cls(data["seat_id"], is_handicap=bool(data.get("is_handicap", False)))
        seat.status = data.get("status", "available")
        return seat
