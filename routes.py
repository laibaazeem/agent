from fastapi import APIRouter, HTTPException, Depends
from typing import List
from models import User, UserLogin, SuperAdmin
from utils import hash_password, verify_password, create_access_token

from fastapi.security import OAuth2PasswordBearer

router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# In-memory "database"
users_db = {}
superadmins_db = {}

# Superadmin Routes
@router.post("/superadmin/register")
def register_superadmin(superadmin: SuperAdmin):
    if superadmin.username in superadmins_db:
        raise HTTPException(status_code=400, detail="Superadmin already exists")
    superadmins_db[superadmin.username] = {
        "username": superadmin.username,
        "email": superadmin.email,
        "password": hash_password(superadmin.password)
    }
    return {"msg": "Superadmin registered successfully"}

@router.post("/superadmin/login")
def login_superadmin(user: UserLogin):
    admin = superadmins_db.get(user.username)
    if not admin or not verify_password(user.password, admin["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token({"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}

@router.get("/superadmin/list")
def list_superadmins():
    return list(superadmins_db.keys())

@router.get("/superadmin/users")
def list_users():
    return list(users_db.keys())

@router.post("/superadmin/add_user")
def add_user(user: User):
    if user.username in users_db:
        raise HTTPException(status_code=400, detail="User already exists")
    users_db[user.username] = {
        "username": user.username,
        "email": user.email,
        "password": hash_password(user.password)
    }
    return {"msg": "User added successfully"}

@router.put("/superadmin/edit_user/{username}")
def edit_user(username: str, user: User):
    if username not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    users_db[username] = {
        "username": user.username,
        "email": user.email,
        "password": hash_password(user.password)
    }
    return {"msg": "User updated successfully"}

@router.delete("/superadmin/delete_user/{username}")
def delete_user(username: str):
    if username not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    del users_db[username]
    return {"msg": "User deleted successfully"}

# User Routes
@router.post("/user/signup")
def user_signup(user: User):
    if user.username in users_db:
        raise HTTPException(status_code=400, detail="User already exists")
    users_db[user.username] = {
        "username": user.username,
        "email": user.email,
        "password": hash_password(user.password)
    }
    return {"msg": "User signed up successfully"}

@router.post("/user/login")
def user_login(user: UserLogin):
    u = users_db.get(user.username)
    if not u or not verify_password(user.password, u["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token({"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}

@router.post("/user/chat")
def user_chat(message: str):
    return {"response": f"Echo: {message}"}
