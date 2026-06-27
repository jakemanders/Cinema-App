import datetime
from .showtime import Showtime

class ShowtimeService:
    def __init__(self):
        self.showtimes: dict[int, Showtime] = {}

    def add_showtime(self, showtime: Showtime) -> None:
        self.showtimes[showtime.showtime_id] = showtime

    def get_showtime(self, showtime_id: int) -> Showtime | None:
        return self.showtimes.get(showtime_id)

    def list_showtimes_for_movie(self, movie_id: int) -> list[Showtime]:
        return [
            s for s in self.showtimes.values()
            if s.movie_id == movie_id
        ]

    def display_seating_chart(self, showtime_id: int) -> dict:
        st = self.get_showtime(showtime_id)
        if not st:
            return {}

        return {
            seat.seat_id: seat.status
            for seat in st.seats
        }

    def list_showtimes_for_date(self, movie_id: int, date_str: str) -> list[Showtime]:
        return [
            s for s in self.showtimes.values()
            if s.movie_id == movie_id and s.start_time.split(" ")[0] == date_str
        ]

    def remove_showtime(self, showtime_id: int) -> None:
        if showtime_id in self.showtimes:
            del self.showtimes[showtime_id]

    def remove_past_showtimes(self, now: datetime.datetime | None = None) -> int:
        import datetime as _datetime

        now = now or _datetime.datetime.now()
        expired = [
            showtime_id
            for showtime_id, showtime in self.showtimes.items()
            if _datetime.datetime.strptime(showtime.start_time, "%Y-%m-%d %H:%M") < now
        ]
        for showtime_id in expired:
            del self.showtimes[showtime_id]
        return len(expired)

    def to_dicts(self) -> list[dict[str, object]]:
        return [showtime.to_persistence_dict() for showtime in self.showtimes.values()]

    def load_showtimes(self, showtimes: list[dict[str, object]]) -> None:
        self.showtimes = {}
        for showtime_data in showtimes:
            showtime = Showtime.from_dict(showtime_data)
            self.showtimes[showtime.showtime_id] = showtime
