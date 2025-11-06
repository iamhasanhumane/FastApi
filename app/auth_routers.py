# Handling User Authentication in FAST API 

from fastapi import Depends , APIRouter , HTTPException , status

from app.utils.auth_utils import hash_password , verify_password , create_accessToken
from .models import Users
from .database import get_db
from sqlalchemy.orm import Session
from .schemas import UserSignup , UserLogin


# create a new router instance 
router = APIRouter(prefix="/auth")

@router.post("/signup") 
def signup_user(user : UserSignup ,db: Session = Depends(get_db)):
    # check if the user is present already
    db_user = db.query(Users).filter(Users.email == user.email).first()

    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email is already registered"
        ) 
    
    # We need to hash the password 
    hashed_password = hash_password(user.password) 

    new_user = Users(
        name = user.name,
        email = user.email,
        hashed_password = hashed_password,
        department = user.department
    )

    db.add(new_user)
    db.commit()

    db.refresh(new_user) 

    return new_user

# New endpoint for Loggin in the user 
@router.post("/login")
def user_login(user : UserLogin, db: Session = Depends(get_db)):
    # check if the user is present or not 
    db_user = db.query(Users).filter(Users.email == user.email).first()

    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User Not Found"
        )
    
    if not verify_password(user.password , db_user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Password Mismatch"
        )
    
    # Generating token --- should have information regarding his identity 
    access_token = create_accessToken(data = {"email" : db_user.email})

    return {
        "access_token" : access_token,
        "status_code" : 200
    }



    

    

    


    

    
    

    

    






   

