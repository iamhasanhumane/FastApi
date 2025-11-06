# Minimal functions required for authentication


from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import JWTError, jwt
from datetime import datetime, timedelta, timezone
from passlib.context import CryptContext
from ..models import Users



pwd_context = CryptContext(schemes=["bcrypt"] , deprecated = "auto") 


from .. import models, schemas
from ..database import get_db


# --- CONFIGURATION ---
SECRET_KEY = "tTKUa9KfkiMHK3xolrnXPZmc2CRQ6rdrb3UtZvG1cHQ=" # CHANGE THIS
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30



def hash_password(password: str):
    # Truncate password to 72 bytes if necessary
    # password_bytes = password.encode('utf-8')
    # if len(password_bytes) > 72:
    #     password = password_bytes[:72].decode('utf-8', errors='ignore')
    return pwd_context.hash(password)


def verify_password(plain_password : str , hashed_password : str):
    return pwd_context.verify(plain_password , hashed_password) 


def create_accessToken(data : dict):
    data_to_encode = data.copy()

    expire_time = datetime.now(timezone.utc) + timedelta(ACCESS_TOKEN_EXPIRE_MINUTES)
    data_to_encode.update({"exp" :expire_time})
    # {email : shubam2@ ,.. , exp : "4:30"}
    encoded_jwt = jwt.encode(data_to_encode , SECRET_KEY , algorithm=ALGORITHM)
    return encoded_jwt

auth_schema = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(token: str = Depends(auth_schema), db: Session = Depends(get_db)):
    try:
        decoded_data = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email = decoded_data.get("email")  # Changed from "email" to "sub" to match the token creation

        print("decoded data", decoded_data) 
        if email is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials"
            )
        
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials"
        )
    
    user = db.query(Users).filter(Users.email == email).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return user 
     
        



