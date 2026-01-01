from fastapi import Depends, HTTPException, status, Request
from app.auth.auth_bearer import JWTBearer
from app.auth.auth_handler import decode_access_token

def get_current_user(token: str = Depends(JWTBearer())) -> str:
    """Return username (use this for per-route Depends)."""
    username = decode_access_token(token)
    if not username:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")
    return username

def require_authenticated_user(request: Request, token: str = Depends(JWTBearer())):
    """Router-level dependency: validates token and stores user on request.state."""
    username = decode_access_token(token)
    if not username:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")
    request.state.user = username