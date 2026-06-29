from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate


def get_all_users(db: Session):
    stmt = select(User).order_by(User.age.desc(), User.name.asc())
    return db.scalars(stmt).all()


def get_user_by_id(db: Session, user_id: int):
    return db.get(User, user_id)


def create_user(db: Session, payload: UserCreate):
    stmt = select(User).where(User.email == payload.email)
    existing = db.scalars(stmt).first()

    if existing:
        return None

    user = User(
        name=payload.name,
        email=payload.email,
        age=payload.age
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def update_user(db: Session, user_id: int, payload: UserUpdate):
    user = db.get(User, user_id)

    if not user:
        return None

    data = payload.model_dump(exclude_unset=True)

    for key, value in data.items():
        setattr(user, key, value)

    db.commit()
    db.refresh(user)

    return user


def delete_user(db: Session, user_id: int):
    user = db.get(User, user_id)

    if not user:
        return False

    db.delete(user)
    db.commit()

    return True