from app.models.user_model import User

users_db = [
    {"id": 1, "name": "Gürkan", "email": "gurkan@example.com"},
    {"id": 2, "name": "Ahmet", "email": "ahmet@example.com"}
           ]

class UserRepository:
    def save_user(self, user_data):
        new_user = User(
            user_id=len(users_db) + 1,
            name=user_data.name,
            email=user_data.email
        )

        users_db.append(new_user)

        return new_user

    def get_all_users(self):
        return users_db
    
    