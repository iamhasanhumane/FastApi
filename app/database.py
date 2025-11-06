# All the code that is required to connect to the db will be present here
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base


# Connecting the application with postgresql database 
DATABSE_URL = "postgresql://postgres:<your_password>@localhost/Courses"


# Create a database engine 
engine = create_engine(DATABSE_URL)


# Need to create a local session between the app and database
SessionLocal = sessionmaker(bind=engine , autoflush=False , autocommit = False)

Base = declarative_base() 

# Dependency function thats gives a DB session for connecting 
def get_db():
    db = SessionLocal() 
    try:
        yield db  
    finally:
        db.close() 


try:
    connection = engine.connect()
    print("Database connection has been established")

    # Retreiving the version of postgresql
    result = connection.execute(text("SELECT version()"))
    db_version = result.scalar()
    print(f"Postgresql version : {db_version}")  

    connection.close()
except Exception:
    print("Failed to connect the database")         
