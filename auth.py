import os
import secrets
from datetime import datetime, timedelta, timezone
from typing import Optional, Dict

from fastapi import HTTPException, Depends, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials, HTTPBearer, HTTPAuthorizationCredentials
from passlib.context import CryptContext
import jwt
from dotenv import load_dotenv

load_dotenv()

# Настройка PassLib для хеширования паролей (задание 6.2)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT настройки (задание 6.4, 6.5)
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "default-secret-key-change-me")
JWT_ALGORITHM = "HS256"
JWT_ACCESS_TOKEN_EXPIRE_MINUTES = 30

# In-memory база для заданий 6.2, 6.4, 6.5, 7.1
fake_users_db: Dict[str, dict] = {}

# База для ролей (задание 7.1)
user_roles: Dict[str, str] = {}  # username -> role

# Basic auth для документации (задание 6.3)
security_basic = HTTPBasic()

def hash_password(password: str) -> str:
    """Хеширует пароль с помощью bcrypt"""
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Проверяет пароль с защитой от тайминг-атак"""
    return pwd_context.verify(plain_password, hashed_password)

def authenticate_user(username: str, password: str) -> Optional[dict]:
    """Аутентифицирует пользователя (задание 6.2, 6.5)"""
    user = fake_users_db.get(username)
    if not user:
        return None
    if not verify_password(password, user["hashed_password"]):
        return None
    return user

def create_jwt_token(username: str) -> str:
    """Создаёт JWT токен (задание 6.4, 6.5)"""
    expiration = datetime.now(timezone.utc) + timedelta(minutes=JWT_ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {
        "sub": username,
        "exp": expiration,
        "iat": datetime.now(timezone.utc)
    }
    return jwt.encode(payload, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)

def verify_jwt_token(token: str) -> str:
    """Проверяет JWT токен и возвращает username"""
    try:
        payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[JWT_ALGORITHM])
        username = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return username
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")

# JWT Bearer security
security_bearer = HTTPBearer(auto_error=False)

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security_bearer)) -> str:
    """Dependency для получения текущего пользователя из JWT"""
    if not credentials:
        raise HTTPException(status_code=401, detail="Not authenticated", headers={"WWW-Authenticate": "Bearer"})
    token = credentials.credentials
    return verify_jwt_token(token)

def auth_user_dependency(credentials: HTTPBasicCredentials = Depends(security_basic)):
    """Dependency для аутентификации Basic Auth (задание 6.2)"""
    username = credentials.username
    password = credentials.password
    
    # Используем secrets.compare_digest для защиты от тайминг-атак при сравнении username
    user = None
    for stored_username in fake_users_db:
        if secrets.compare_digest(stored_username, username):
            user = fake_users_db[stored_username]
            break
    
    if not user or not verify_password(password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Basic"},
        )
    return user