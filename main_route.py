# type: ignore

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.responses import RedirectResponse
from models import User
from dependencies import get_session, check_token
from main \
    import bcrypt_context, SECRET_KEY, ALGORITHM, ACESS_TOKEN_EXPIRE_MINUTES
from schemas import UserSchema, LoginSchema
from sqlalchemy.orm import Session
from jose import jwt
from datetime import datetime, timezone, timedelta

main_router = APIRouter(prefix='', tags=['main'])


def create_token(user_id, duracao_token=ACESS_TOKEN_EXPIRE_MINUTES):
    expdate = datetime.now(timezone.utc) + \
        timedelta(minutes=duracao_token)
    dict_info = {"user": user_id, "exp": expdate}
    jwt_token = jwt.encode(dict_info, SECRET_KEY, ALGORITHM)
    return jwt_token


def auth_user(email, password, session: Session = Depends(get_session)):
    user = session.query(User).filter(User.email == email).first()
    if not user:
        return False

    if not bcrypt_context.verify(password, user.password):
        return False

    return user


@main_router.get('/')
async def home():
    return RedirectResponse(url="/docs")


@main_router.post('/register')
async def register(user_schema: UserSchema,
                   session: Session = Depends(get_session)):

    user = session.query(User).filter(
        User.email == user_schema.email).first()  # type: ignore
    if user:
        raise HTTPException(status_code=400,
                            detail="Email already registered")
    else:
        cryptpassword = bcrypt_context.hash(user_schema.password)
        new_user = User(user_schema.name, user_schema.email, cryptpassword,
                        user_schema.active, user_schema.admin)  # type: ignore
        session.add(new_user)
        session.commit()
        return {"message": f"user: {user_schema.name} created succesfuly"}


@main_router.post('/login')
async def login(login_schema: LoginSchema,
                session: Session = Depends(get_session)):
    user = auth_user(login_schema.email, login_schema.password, session)
    if not user:
        raise HTTPException(status_code=400, detail="Invalid email/password.")

    access_token = create_token(user.id)
    refresh_token = create_token(user.id, duracao_token=10080)
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "Bearer"
    }


@main_router.post('/loginform')
async def loginform(form: OAuth2PasswordRequestForm = Depends(),
                    session: Session = Depends(get_session)):
    user = auth_user(form.username, form.password, session)
    if not user:
        raise HTTPException(status_code=400, detail="Invalid email/password.")

    access_token = create_token(user.id)
    return {
        "access_token": access_token,
        "token_type": "Bearer"
    }


@main_router.get('/refresh')
async def refresh_token(user: User = Depends(check_token)):
    acess_token = create_token(user.id)
    return {
        "acess_token": acess_token,
        "token_type": "Bearer"
    }
