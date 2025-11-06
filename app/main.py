# This is the main entry point of the backend app 
from .users_routers import router 
from .auth_routers import router as authrouter

# Creating a simple fast api app instance 
from . import models
from fastapi import FastAPI
from .database import engine
from .database import Base

app = FastAPI()


Base.metadata.create_all(bind = engine) 


app.include_router(router)  
app.include_router(authrouter)   


