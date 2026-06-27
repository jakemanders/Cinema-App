from datetime import datetime


class Payment:
    """
    Represents a payment record for a purchased ticket
    
    """

    # Constructor for a Payment object.
    def __init__(
        self,
        payment_id: int,
        user_id: int,
        ticket_id: int,
        payment_time: str | None = None,
    ) -> None:

        # Basic identifying information
        self.payment_id = payment_id
        self.user_id = user_id
        self.ticket_id = ticket_id

        # Timestamp when payment was made
        self.payment_time = (
            payment_time or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )

    # Convert payment fields into a dictionary
    def to_dict(self) -> dict:
        return {
            "payment_id": self.payment_id,
            "user_id": self.user_id,
            "ticket_id": self.ticket_id,
            "payment_time": self.payment_time,
        }
