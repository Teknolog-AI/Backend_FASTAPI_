from app.repositories.user_repository import UserRepository

class UserService:
    def __init__(self):
        self.repository = UserRepository()

    def create_user(self, user_data):
        return self.repository.save_user(user_data)

    def list_users(self):
        return self.repository.get_all_users()