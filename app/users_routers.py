# we are creating or implemenitng the api -- users model

from fastapi import Depends , APIRouter, HTTPException , status
from .models import Users
from .database import get_db
from sqlalchemy.orm import Session
from .schemas import User , UpdateUser
from .utils.auth_utils import get_current_user



# create a new router instance 
router = APIRouter()


@router.post("/create-user/{name}/{email}/{department}") 
def create_user(name: str , email: str , department: str , db: Session = Depends(get_db)):

    # create a new user with name , email and department
    new_user = Users(name = name , email = email , department = department)

    # Need to add this inside database table -- users
    db.add(new_user) 

    # commiting to the database
    db.commit() 

    return new_user

@router.post("/create")
def create(user :  User , db: Session = Depends(get_db)):

    new_user = Users(
        name = user.name , 
        email = user.email,
        department = user.department
    )

    db.add(new_user)

    db.commit()

    return {"message" : "User Created Successfully" }


@router.patch("/update/{id}")
def update_user(user: UpdateUser, id: int, db: Session = Depends(get_db)):
    # First retrieve the user
    retrieved_user = db.query(Users).filter(Users.id == id).first()

    if not retrieved_user:
        return {
            "message": "User not found",
            "status_code": 404
        }
    
    # Update only the fields that are provided (not None)
    user_data = user.dict(exclude_unset=True)  # Only get the fields that were actually provided
    print("user_data", user_data) 
    for field, value in user_data.items():
        setattr(retrieved_user, field, value)

    
    db.commit() 

    return {
        "message": "User updated successfully",
        "updated_user": {
            "id": retrieved_user.id,
            "name": retrieved_user.name,
            "email": retrieved_user.email,
            "department": retrieved_user.department,
            "created_at": retrieved_user.created_at
        }
    }


@router.get("/user")
def user():
   return {"message" : "This is user page "} 


# Write a route that gives me the details of the user given the token -- protected
@router.get("/get/{id}")
def get_user(
    id : int,
    db: Session = Depends(get_db),
    current_user : Users = Depends(get_current_user)
):
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail = "User Not Found"
        )
    
    return current_user
    

