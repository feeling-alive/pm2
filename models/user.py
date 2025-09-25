from datetime import datetime

class User:
    def __init__(
        self, user_id: int, login: str, password: str,
        role: str, last_login: datetime,
        blocked: bool, first_login: bool, failed_attempts: int
    ):
        self.user_id = user_id
        self.login = login
        self.password = password
        self.role = role
        self.last_login = last_login
        self.blocked = blocked
        self.first_login = first_login
        self.failed_attempts = failed_attempts

    def __repr__(self):
        return f"<User {self.login} ({self.role})>"
