from fastapi import APIRouter
from app.models import UserModel
from app.schemas.user import UserCreate, UserResponse, UserLogin
from sqlalchemy.orm import Session
from fastapi import Depends
from app.database import get_db
from app.core.security import hash_password, verify_password

router = APIRouter(
    prefix="/users",
    tags=["users"],
)


@router.get("/", response_model=list[UserResponse])
def read_users(db: Session = Depends(get_db)):
    users = db.query(UserModel).all()
    return users


@router.post("/create-user", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):

    hashed_password = hash_password(user.password)
    user.password = hashed_password

    db_user = UserModel(name=user.name, email=user.email, password=user.password)

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


@router.post("/login")
def login_user(user_schema: UserLogin, db: Session = Depends(get_db)):

    user = db.query(UserModel).filter(UserModel.email == user_schema.email).first()

    if not user:
        return {"error": "Invalid email or password"}

    if not verify_password(user_schema.password, user.password):
        return {"error": "Invalid password"}

    return {"message": "Login successful"}
