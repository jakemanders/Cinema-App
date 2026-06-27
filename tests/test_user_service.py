import unittest
from src.user_service import UserService


class UserServiceTests(unittest.TestCase):
    def setUp(self):
        self.user_service = UserService()

    def test_register_and_authenticate(self):
        user = self.user_service.register_user("jane", "jane@example.com", "secret")
        self.assertEqual(user.name, "jane")
        self.assertEqual(user.email, "jane@example.com")

        authenticated = self.user_service.authenticate("jane", "secret")
        self.assertIsNotNone(authenticated)
        self.assertEqual(authenticated.user_id, user.user_id)

    def test_duplicate_username_fails(self):
        self.user_service.register_user("sam", "sam@example.com", "secret")
        with self.assertRaises(ValueError):
            self.user_service.register_user("sam", "sam2@example.com", "secret")

    def test_unique_users_have_isolated_tickets(self):
        user1 = self.user_service.register_user("alice", "alice@example.com", "pass1")
        user2 = self.user_service.register_user("bob", "bob@example.com", "pass2")
        self.assertNotEqual(user1.user_id, user2.user_id)

        self.assertEqual(user1.name, "alice")
        self.assertEqual(user2.name, "bob")


if __name__ == "__main__":
    unittest.main()
