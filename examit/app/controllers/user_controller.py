from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.user import UserCreate, UserUpdate, UserOut
from app.services import user_service

router = APIRouter(prefix="/users", tags=["users"])


# ✅ ГОТОВО — GET список (помни: сервис уже отдаёт отсортированный список)
@router.get("/", response_model=list[UserOut])
def list_users(db: Session = Depends(get_db)):
    """Дaeт список пользователей"""
    return user_service.get_all_users(db)


# ✅ ГОТОВО — GET по id (пример 404)
@router.get("/{user_id}", response_model=UserOut)
def get_user(user_id: int, db: Session = Depends(get_db)):
    """Ищет пользователя по id"""
    user = user_service.get_user_by_id(db, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.post("/", response_model=UserOut, status_code=201)
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    user = user_service.create_user(db, payload)
    if user is None:
        raise HTTPException(status_code=409, detail="Email already exists")  
    return user   


# TODO: PUT /{user_id}
#   - вызови service.update_user
#   - если None — 404; иначе верни обновлённого пользователя
@router.put("/{user_id}", response_model=UserOut)
def update_user(user_id: int, payload: UserUpdate, db: Session = Depends(get_db)):
    user = user_service.update_user(db, user_id, payload)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


# TODO: DELETE /{user_id}  (status_code=204)
#   - вызови service.delete_user
#   - если False — 404; при успехе верни 204 без тела
@router.delete("/{user_id}", status_code=204)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    success = user_service.delete_user(db, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")
    return None