from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from schemas import User
from database import get_user_by_id

security = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> User:
    """
    Simple authentication dependency for demo purposes.
    In a real application, you would validate JWT tokens here.
    For now, we'll just return a default user.
    """
    # For demo purposes, we'll just return the first user
    # In a real app, you'd validate the token and extract user info
    user_data = get_user_by_id(1)  # Default to user ID 1 for demo
    if not user_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return User(**user_data)
