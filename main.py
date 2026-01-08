from fastapi import FastAPI
# from router.demo import router as demo_router
from router.todo import router as todo_router

app = FastAPI()

# app.include_router(demo_router)
app.include_router(todo_router)




