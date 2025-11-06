# We define all the schemas of the application 

from typing import Optional
from pydantic import BaseModel , EmailStr


class User(BaseModel):
    name : str
    email : str
    department : str 


class UpdateUser(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    department: Optional[str] = None  


# This pydantic model is used for creating an account or signing up in the application
class UserSignup(BaseModel):
    name : str
    email : EmailStr
    password : str
    department : str  


# This pydantic model is used for logging in the account
class UserLogin(BaseModel):
    email : EmailStr
    password : str

 