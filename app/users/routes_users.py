from fastapi import APIRouter, Depends, HTTPException, status
from app.auth.auth_bearer import JWTBearer
from app.auth.auth_handler import decode_access_token
from app.users.service import get_user_details
from app.auth.deps import get_current_user, require_authenticated_user
from app.schema.users import UserCreate

public_router = APIRouter()
protected_router = APIRouter(dependencies=[Depends(require_authenticated_user)])


@public_router.get("/getUserDetails")
def get_user(current_user: str = Depends(get_current_user)):
   user_info = get_user_details(current_user)
   return {"user": user_info, "message": "Access granted!"}


@protected_router.post("/createUser")
def create_user(user: UserCreate):
    user_name = user.username
    return {"message": f"{user_name} User creation endpoint"}

@public_router.get("/error")
async def trigger_error():
    raise ValueError("Something broke!") 



router = APIRouter()
router.include_router(public_router)
router.include_router(protected_router)