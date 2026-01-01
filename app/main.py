from fastapi import FastAPI
from app.auth.routes_auth import router as auth_router
from app.users.routes_users import router as user_router
from app.core.middleware import GlobalExceptionMiddleware

app = FastAPI(title="FastAPI JWT Example")

# Register global middleware
app.add_middleware(GlobalExceptionMiddleware)





app.include_router(auth_router, prefix="/auth", tags=["Auth"])
app.include_router(user_router, prefix="/users", tags=["Users"])
