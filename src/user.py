class User:
    """
    Represents a regular customer/user account.
    """

    # Constructor for a User object.
    def __init__(self, user_id: int, email: str, name: str) -> None:
        self.user_id = user_id
        self.email = email
        self.name = name

    # Update basic profile fields for this user.
    def update_profile(self, name: str | None = None, email: str | None = None) -> None:
        if name is not None:
            self.name = name
        if email is not None:
            self.email = email

    def to_dict(self) -> dict[str, object]:
        return {
            "user_id": self.user_id,
            "name": self.name,
            "email": self.email,
            "role": getattr(self, "role", "customer"),
        }

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> "User":
        user = cls(
            user_id=int(data["user_id"]),
            email=str(data["email"]),
            name=str(data["name"]),
        )
        return user


class Admin(User):
    """
    Represents an administrator account with extra privileges.
    """

    # Constructor for an Admin object (inherits from User).
    def __init__(self, user_id: int, email: str, name: str) -> None:
        super().__init__(user_id, email, name)
        self.role = "admin"

    def to_dict(self) -> dict[str, object]:
        data = super().to_dict()
        data["role"] = "admin"
        return data
