from .ticket import Ticket
from .payment import Payment

class TicketService:
    def __init__(self):
        self.tickets: dict[int, Ticket] = {}
        self.payments: dict[int, Payment] = {}
        self.next_ticket_id = 1
        self.next_payment_id = 1

    def purchase_ticket(self, user_id: int, showtime, seat_id: str):
        seat = showtime.get_seat(seat_id)

        if seat is None or seat.status != "on_hold":
            raise ValueError("Seat must be on hold before purchase.")

        seat.mark_reserved()

        ticket = Ticket(
            ticket_id=self.next_ticket_id,
            user_id=user_id,
            showtime_id=showtime.showtime_id,
            seat_id=seat_id,
        )

        self.tickets[self.next_ticket_id] = ticket
        self.next_ticket_id += 1

        payment = Payment(
            payment_id=self.next_payment_id,
            user_id=user_id,
            ticket_id=ticket.ticket_id,
        )
        self.payments[self.next_payment_id] = payment
        self.next_payment_id += 1

        return ticket, payment

    def list_tickets_for_user(self, user_id: int) -> list[Ticket]:
        return [ticket for ticket in self.tickets.values() if ticket.user_id == user_id]

    def list_tickets(self) -> list[Ticket]:
        return list(self.tickets.values())

    def to_dicts(self) -> list[dict[str, object]]:
        return [ticket.to_dict() for ticket in self.tickets.values()]

    def to_payment_dicts(self) -> list[dict[str, object]]:
        return [payment.to_dict() for payment in self.payments.values()]

    def load_data(
        self,
        tickets: list[dict[str, object]],
        payments: list[dict[str, object]],
        next_ticket_id: int,
        next_payment_id: int,
    ) -> None:
        self.tickets = {}
        self.payments = {}
        self.next_ticket_id = int(next_ticket_id)
        self.next_payment_id = int(next_payment_id)
        for ticket_data in tickets:
            ticket = Ticket(
                ticket_id=int(ticket_data["ticket_id"]),
                user_id=int(ticket_data["user_id"]),
                showtime_id=int(ticket_data["showtime_id"]),
                seat_id=str(ticket_data["seat_id"]),
                purchase_time=str(ticket_data.get("purchase_time")),
            )
            self.tickets[ticket.ticket_id] = ticket
        for payment_data in payments:
            payment = Payment(
                payment_id=int(payment_data["payment_id"]),
                user_id=int(payment_data["user_id"]),
                ticket_id=int(payment_data["ticket_id"]),
                payment_time=str(payment_data.get("payment_time")),
            )
            self.payments[payment.payment_id] = payment
