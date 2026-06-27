from .user import User, Admin


class UserService:
    def __init__(self):
        self.users: dict[str, User] = {}
        self.credentials: dict[str, str] = {}
        self.next_user_id = 1
        self._create_admin_user()

    def _create_admin_user(self) -> None:
        admin = Admin(user_id=0, email="admin@cinemaapp.local", name="Cinema Admin")
        self.users["admin"] = admin
        self.credentials["admin"] = "admin"

    def register_user(self, username: str, email: str, password: str) -> User:
        username = username.strip()
        email = email.strip()
        password = password.strip()

        if not username or not email or not password:
            raise ValueError("Username, email, and password are required.")
        if username in self.users:
            raise ValueError("Username already exists.")

        user = User(user_id=self.next_user_id, email=email, name=username)
        self.users[username] = user
        self.credentials[username] = password
        self.next_user_id += 1
        return user

    def authenticate(self, username: str, password: str) -> User | None:
        username = username.strip()
        password = password.strip()

        if not username or not password:
            return None

        if username in self.credentials and self.credentials[username] == password:
            return self.users[username]

        return None

    def get_user_by_id(self, user_id: int) -> User | None:
        for user in self.users.values():
            if user.user_id == user_id:
                return user
        return None

    def to_dicts(self) -> list[dict[str, object]]:
        return [user.to_dict() for user in self.users.values()]

    def load_users(self, users: list[dict[str, object]], credentials: dict[str, str], next_user_id: int) -> None:
        self.users = {}
        self.credentials = credentials.copy()
        self.next_user_id = int(next_user_id)
        self._create_admin_user()
        for user_data in users:
            username = str(user_data["name"])
            if user_data.get("role") == "admin":
                user = Admin(
                    user_id=int(user_data["user_id"]),
                    email=str(user_data["email"]),
                    name=username,
                )
            else:
                user = User.from_dict(user_data)
            self.users[username] = user
