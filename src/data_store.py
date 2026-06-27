import json
from pathlib import Path
from typing import Any

from .movie_service import MovieService
from .showtime_service import ShowtimeService
from .ticket_service import TicketService
from .user_service import UserService


def _read_json_file(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json_file(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


class DataStore:
    def __init__(self, root_path: Path | None = None):
        self.root_path = Path(root_path or Path(__file__).resolve().parent.parent)
        self.store_file = self.root_path / "data" / "store.json"

    def load_state(
        self,
        user_service: UserService,
        movie_service: MovieService,
        showtime_service: ShowtimeService,
        ticket_service: TicketService,
    ) -> bool:
        data = _read_json_file(self.store_file)
        if not data:
            return False

        user_service.load_users(
            data.get("users", []),
            data.get("credentials", {}),
            data.get("next_user_id", user_service.next_user_id),
        )
        movie_service.load_movies(data.get("movies", []))
        showtime_service.load_showtimes(data.get("showtimes", []))
        ticket_service.load_data(
            data.get("tickets", []),
            data.get("payments", []),
            data.get("next_ticket_id", ticket_service.next_ticket_id),
            data.get("next_payment_id", ticket_service.next_payment_id),
        )
        return True

    def save_state(
        self,
        user_service: UserService,
        movie_service: MovieService,
        showtime_service: ShowtimeService,
        ticket_service: TicketService,
    ) -> None:
        state = {
            "next_user_id": user_service.next_user_id,
            "users": user_service.to_dicts(),
            "credentials": user_service.credentials,
            "movies": movie_service.to_dicts(),
            "showtimes": showtime_service.to_dicts(),
            "tickets": ticket_service.to_dicts(),
            "payments": ticket_service.to_payment_dicts(),
            "next_ticket_id": ticket_service.next_ticket_id,
            "next_payment_id": ticket_service.next_payment_id,
        }
        _write_json_file(self.store_file, state)
