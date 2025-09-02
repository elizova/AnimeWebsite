from datetime import datetime, timedelta
from typing import Optional, cast
import os

from jose import jwt
from passlib.context import CryptContext

_secret_key = os.getenv("SECRET_KEY")

if not _secret_key:
    raise ValueError("SECRET_KEY environment variable is not set. Please define it in your .env file.")

# After the check, _secret_key is guaranteed to be str; assign to constant for use below
SECRET_KEY: str = cast(str, _secret_key)

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def decode_access_token(token: str):
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM]) 