from fastapi import APIRouter
from app.schemas.user_schema import UserCreate
from app.services.user_service import UserService

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

service = UserService()

@router.post("/")
def create_user(user_data: UserCreate):
    created_user = service.create_user(user_data)

    return {
        "id": created_user.id,
        "name": created_user.name,
        "email": created_user.email
    }

@router.get("/")
def list_users():
    users = service.list_users()

    return [
        {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }
        for user in users
    ]
    