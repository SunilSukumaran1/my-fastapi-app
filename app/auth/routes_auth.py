from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta
from app.auth.auth_handler import create_access_token, get_password_hash, verify_password
from app.config import ACCESS_TOKEN_EXPIRE_MINUTES

router = APIRouter()

# Demo user (in production → use database)
fake_user = {
    "username": "admin",
    "hashed_password": get_password_hash("admin123")
}

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    if form_data.username != fake_user["username"] or not verify_password(form_data.password, fake_user["hashed_password"]):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid username or password")
    
    token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token(data={"sub": form_data.username}, expires_delta=token_expires)
    return {"access_token": token, "token_type": "bearer"}
