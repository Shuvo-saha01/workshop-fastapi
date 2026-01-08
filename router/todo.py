from fastapi import APIRouter
from bson import ObjectId
from pydantic import BaseModel


from database.db import user_collection

router = APIRouter(prefix="/todo")


class Task(BaseModel):
    name: str
    finished: bool


def task_helper(result) -> dict:
    return {
        "id" : str(result["_id"]),
        "task" : result["name"],
        "finished" : result["finished"]
    }
    
    
@router.post("/")
def create_todo(data : Task):
    """ 
    creating a todo in database
    """
    
    result = user_collection.insert_one(data.dict())
    
    created_task = user_collection.find_one({"_id" : result.inserted_id })
    
    return task_helper(created_task)



@router.get("/")
def read_todo():
    
    result = user_collection.find()
    task = []
    for x in result:
        task.append(task_helper(x))
    return task


@router.put("/{task_id}")
def update_todo(data : Task, task_id: str):
    
    result = user_collection.update_one(
        {"_id" : ObjectId(task_id)},
        {"$set" : data.dict()}
    )

    
    return {
        "message" : "task updated"
    }
    
    
@router.delete("/{task_id}")
def delete_todo(task_id: str):
    
    result = user_collection.delete_one({"_id" : ObjectId(task_id)})
    
    return {
        "message" : "deleted successfully"
    }

