# Creating and defining database models 
from sqlalchemy import TIMESTAMP, Column, Integer, String, text, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base


# This is User Table 
class Users(Base):
    __tablename__ = "users" 

    id = Column(Integer, primary_key=True, nullable=False, autoincrement=True)   
    name = Column(String, nullable=False)
    hashed_password = Column(String, nullable=False) 
    department = Column(String, nullable=False)
    email = Column(String)   
    created_at = Column(TIMESTAMP(timezone=True), server_default=text('NOW()'))
    
    # Relationship with Courses - one user can have many courses
    courses = relationship("Courses", back_populates="user")


# course --- > course.user


class Courses(Base):
    __tablename__ = "courses"  # Fixed table name

    id = Column(Integer, primary_key=True, nullable=False, autoincrement=True)   
    course_name = Column(String, nullable=False)
    department = Column(String, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), server_default=text('NOW()'))
    
    # Foreign key to link with Users table
    user_id = Column(Integer, ForeignKey('users.id', ondelete="CASCADE"), nullable=False)
    
    # Relationship with Users - many courses belong to one user
    user = relationship("Users", back_populates="courses")

