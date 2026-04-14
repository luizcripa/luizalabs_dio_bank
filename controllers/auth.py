from fastapi import status, APIRouter
from schemas.auth import LoginIn
from views.auth import LoginOut
from security import sign_jwt

router = APIRouter(prefix="/auth") #,tags=["auth"])


@router.post("/login", response_model= LoginOut,status_code=status.HTTP_200_OK)
async def login(data: LoginIn ):    
    return sign_jwt(user_id = data.user_id)
  