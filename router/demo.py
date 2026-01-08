from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/demo")

@router.get("/")
def check_health():
    return {
        "message" : "server is running"
    }
    
    
@router.get("/{username}")
def say_name(username: str) -> dict:
    return {
        "username" : f"username is {username}"
    }
    
    
    
class student(BaseModel):
    name: str
    id : int
    
classroom = []
    
@router.post("/")
def create_student(user : student):
    classroom.append(user)
    return classroom