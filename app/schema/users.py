from pydantic import BaseModel, Field, field_validator
import re

class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: str = Field(...)
    password: str = Field(..., min_length=8)

    @field_validator('username')
    def validate_username(cls, v):
        if ' ' in v:
            raise ValueError('Username must not contain spaces')
        return v
    
    @field_validator('email')
    def validate_email(cls, v):
        email_regex = r'^[\w\.-]+@[\w\.-]+\.\w{2,4}$'
        if not re.fullmatch(email_regex, v):
            raise ValueError('Invalid email format')
        return v