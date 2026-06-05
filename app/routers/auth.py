from fastapi import APIRouter
from fastapi import HTTPException

from app.schemas.user import UserCreate
from app.schemas.user import UserLogin

from app.models.user import User

from app.database import SessionLocal

from app.services.security import hash_password
from app.services.security import verify_password

from app.services.jwt_service import create_access_token

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

@router.post("/register")
def register(user: UserCreate):

    db = SessionLocal()

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email ya registrado"
        )

    new_user = User(
        username=user.username,
        email=user.email,
        password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()

    return {
        "message": "Usuario registrado"
    }

@router.post("/login")
def login(user: UserLogin):

    db = SessionLocal()

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not existing_user:
        raise HTTPException(
            status_code=401,
            detail="Credenciales inválidas"
        )

    valid = verify_password(
        user.password,
        existing_user.password
    )

    if not valid:
        raise HTTPException(
            status_code=401,
            detail="Credenciales inválidas"
        )

    token = create_access_token({
        "user_id": existing_user.id
    })

    return {
        "access_token": token
    }