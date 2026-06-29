from fastapi import FastAPI
from app.database import Base, engine
from app.controllers.user_controller import router

Base.metadata.create_all(bind=engine)

STUDENT_ID = "твоё_фамилия_имя_группа"

app = FastAPI(title="FastAPI Basics Task")

app.include_router(router)


@app.get("/")
def root():
    return {"status": "ok"}