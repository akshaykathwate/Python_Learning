from fastapi import FastAPI
from .database import engine, Base
from .routers import auth, users, todos

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(todos.router)

@app.get("/")
async def root():
    return {"message": "Welcome to the FastAPI Todo App!"}
