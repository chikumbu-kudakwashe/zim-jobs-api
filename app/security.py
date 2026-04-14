import jwt
from pwdlib import PasswordHash
from app.config import settings
from datetime import datetime, timedelta, timezone
from fastapi import HTTPException


password_hash = PasswordHash.recommended()

def get_password_hash(password: str) -> str:
    return password_hash.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hash.verify(plain_password, hashed_password)

SECRET = settings.SECRET_KEY
class AuthTokens:
    @staticmethod
    def create_token_pair(user_id: int):
        access_token = AuthTokens.create_access_token(user_id)
        r_payload = {
            "sub": str(user_id), 
            "type": "refresh", 
            "exp": datetime.now(timezone.utc) + timedelta(days=7)
        }
        refresh_token = jwt.encode(r_payload, SECRET, algorithm="HS256")
        
        return {
            "access_token": access_token,
            "refresh_token": refresh_token
        }
    
    @staticmethod
    def create_access_token(user_id: int):
        a_payload = {
            "sub": str(user_id), 
            "type": "access", 
            "exp": datetime.now(timezone.utc) + timedelta(minutes=15)
        }
        return jwt.encode(a_payload, SECRET, algorithm="HS256")

    @staticmethod
    def refresh_token(token: str):
        try:
            payload = jwt.decode(token, SECRET, algorithms=["HS256"])
            
            if payload.get("type") != "refresh":
                raise HTTPException(status_code=401, detail="Invalid token type")
            
            user_id = payload.get("sub")
            if not user_id:
                raise HTTPException(status_code=401, detail="Invalid token payload")

            # Fixed the typo here: "access_token"
            return {"access_token": AuthTokens.create_access_token(user_id)}
            
        except jwt.ExpiredSignatureError:
            raise HTTPException(status_code=401, detail="Token has expired")
        except jwt.InvalidTokenError:
            raise HTTPException(status_code=401, detail="Invalid token")


