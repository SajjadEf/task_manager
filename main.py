from fastapi import FastAPI
from database import engine, Base
from routers import tasks, users  # ← users رو اضافه کن
import auth

app = FastAPI(title="Task Manager API", version="1.0.0")

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(tasks.router)
app.include_router(users.router)  # ← این خط رو اضافه کن

@app.get("/")
def root():
    return {"message": "Task Manager API is running"}