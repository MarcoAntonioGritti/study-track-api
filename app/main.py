from fastapi import FastAPI, Depends
from .database import engine, Base, get_db
from .models import UserModel
from .schemas import UserCreate, UserResponse
from sqlalchemy.orm import Session


app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.post("/users", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = UserModel(name=user.name, email=user.email, password=user.password)

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user
