from datetime import datetime, timedelta
from .reservation import Reservation

class ReservationService:
    def __init__(self):
        self.reservations: dict[int, Reservation] = {}
        self.next_reservation_id = 1

    def create_reservation(self, user_id: int, showtime, seat_id: str) -> Reservation:
        seat = showtime.get_seat(seat_id)

        if not seat or not seat.is_available():
            raise ValueError("Seat not available.")

        seat.mark_on_hold()

        reservation = Reservation(
            reservation_id=self.next_reservation_id,
            user_id=user_id,
            showtime_id=showtime.showtime_id,
            seat_id=seat_id
        )

        self.reservations[self.next_reservation_id] = reservation
        self.next_reservation_id += 1
        return reservation


    def cancel_reservation(self, reservation_id: int, showtime) -> None:
        res = self.reservations.get(reservation_id)
        if not res:
            return

        seat = showtime.get_seat(res.seat_id)
        if seat:
            seat.mark_available()

        del self.reservations[reservation_id]

    def clear_expired_holds(self, showtime):
        now = datetime.now()

        expired = []

        for r in self.reservations.values():
            hold_time = datetime.strptime(r.hold_start_time, "%Y-%m-%d %H:%M:%S")
            if now - hold_time > timedelta(minutes=5):
                expired.append(r)

        for r in expired:
            seat = showtime.get_seat(r.seat_id)
            if seat:
                seat.mark_available()
