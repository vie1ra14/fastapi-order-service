from models import db  # type: ignore
from sqlalchemy.orm import sessionmaker, Session
from models import User
from fastapi import Depends, HTTPException
from jose import jwt, JWTError
from main import SECRET_KEY, ALGORITHM, oauth2_schema


def get_session():
    try:
        Session = sessionmaker(bind=db)
        session = Session()
        yield session
    finally:
        session.close()


def check_token(token: str = Depends(oauth2_schema),
                session: Session = Depends(get_session)):
    try:
        jwt_decoded = jwt.decode(token, SECRET_KEY, ALGORITHM)
        user_id = jwt_decoded.get("user")

    except JWTError:
        raise HTTPException(status_code=401, detail="Denied")

    user = session.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=401, detail="Denied Acess")
    return user
