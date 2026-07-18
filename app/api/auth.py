from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import uuid

router = APIRouter()

class LoginRequest(BaseModel):
    email: str
    password: str

class SignupRequest(BaseModel):
    name: str
    email: str
    password: str
    company: str

# In-memory storage for demo purposes
mock_users_db = {}

@router.post("/login")
async def login(request: LoginRequest):
    user = mock_users_db.get(request.email)
    if not user:
        # Auto-create user for demo convenience after server restarts
        user_id = str(uuid.uuid4())
        user = {
            "_id": user_id,
            "name": request.email.split("@")[0],
            "email": request.email,
            "password": request.password, 
            "company": "Demo Company"
        }
        mock_users_db[request.email] = user
    
    if user.get("password") != request.password:
        raise HTTPException(status_code=401, detail="Invalid email or password")
        
    return {
        "status": "success", 
        "user_id": str(user["_id"]), 
        "name": user.get("name"), 
        "email": user.get("email"),
        "company": user.get("company")
    }

@router.post("/signup")
async def signup(request: SignupRequest):
    if request.email in mock_users_db:
        raise HTTPException(status_code=400, detail="Email already registered")
        
    user_id = str(uuid.uuid4())
    new_user = {
        "_id": user_id,
        "name": request.name,
        "email": request.email,
        "password": request.password, 
        "company": request.company
    }
    
    mock_users_db[request.email] = new_user
    return {
        "status": "success", 
        "user_id": user_id, 
        "name": request.name, 
        "email": request.email,
        "company": request.company
    }
