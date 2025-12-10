from fastapi import APIRouter, HTTPException, status
from database.connection import Database
from models.users import User, UserSignIn
from beanie import PydanticObjectId
from typing import List

user_router = APIRouter(
    tags=["User"] 
)

user_database = Database(User)


@user_router.post("/signup")
async def sign_user_up(user: User) -> dict:
    user_exist = await User.find_one(User.email == user.email)
    
    if user_exist:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with email provided exists already."
        )
    
    await user_database.save(user)
    
    return {
        "message": "User created successfully"
    }

@user_router.post("/signin")
async def sign_user_in(user: UserSignIn) -> dict:
    user_exist = await User.find_one(User.email == user.email)
    
    if not user_exist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User with email does not exist."
        )
    
    if user_exist.password == user.password:
        return {
            "message": "User signed in successfully."
        }
    
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid details passed."
    )

@user_router.get("/", response_model=List[User])
async def get_all_users() -> List[User]:
    users = await user_database.get_all()
    return users

@user_router.get("/{id}", response_model=User)
async def get_user(id: PydanticObjectId) -> User:
    user = await user_database.get(id)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User with supplied ID does not exist"
        )
    
    return user

@user_router.put("/{id}")
async def update_user(id: PydanticObjectId, user_data: dict) -> dict:
    updated_user = await user_database.update(id, user_data)
    
    if not updated_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User with supplied ID does not exist"
        )
    
    return {
        "message": "User updated successfully",
        "user": updated_user
    }

@user_router.delete("/{id}")
async def delete_user(id: PydanticObjectId) -> dict:
    success = await user_database.delete(id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User with supplied ID does not exist"
        )
    
    return {
        "message": "User deleted successfully."
    }

@user_router.get("/{id}/events")
async def get_user_events(id: PydanticObjectId) -> dict:
    user = await user_database.get(id)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    if user.events:
        await user.fetch_all_links()
    
    return {
        "user": user.email,
        "events": user.events if user.events else []
    }
