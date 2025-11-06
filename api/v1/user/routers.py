from fastapi import APIRouter, status

from api.v1.user.schemas import UserCreate, UserList, UserView

router = APIRouter(prefix="/users", tags=["User"])

users = {
    1: {
    "id": 1,
    "username": "Jose",
    "email": "Jose@gmail.com"
},
    2: {
    "id": 2,
    "username": "Jose",
    "email": "Maria@gmail.com"
    }
}
@router.get("/", response_model=UserList, status_code=status.HTTP_200_OK)
def get_all_users():
    return {users.values()}

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=UserView)
def create_user(user: UserCreate): 
    new_id = max(users.keys()) + 1
    new_user =  {new_id: user.model_dump()}
    new_user[new_id]["id"] = new_id
    users.update(new_user)
    return new_user
