from typing import Optional
from pydantic import BaseModel, Field


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    username: Optional[str] = None


class UserBase(BaseModel):
    username: str = Field(..., max_length=50)


class UserCreate(UserBase):
    password: str = Field(..., min_length=4)


class User(UserBase):
    id: int
    is_active: bool
    is_admin: bool

    class Config:
        orm_mode = True


class Genre(BaseModel):
    id: int
    name: str

    model_config = {"from_attributes": True}


class Character(BaseModel):
    id: int
    name: str
    image_url: Optional[str]

    model_config = {"from_attributes": True}


class AnimeBase(BaseModel):
    id: int
    title: str
    synopsis: Optional[str]
    episodes: Optional[int]
    score: Optional[float]
    year: Optional[int]
    image_url: Optional[str]
    trailer_url: Optional[str]
    genres: Optional[list[Genre]] = []
    characters: Optional[list[Character]] = []


class AnimeCreate(AnimeBase):
    genres: Optional[list[str]] = []
    characters: Optional[list[str]] = []


class AnimeUpdate(BaseModel):
    title: Optional[str] = None
    synopsis: Optional[str] = None
    episodes: Optional[int] = None
    score: Optional[float] = None
    year: Optional[int] = None
    image_url: Optional[str] = None
    trailer_url: Optional[str] = None


class Anime(AnimeBase):
    model_config = {"from_attributes": True}


class AnimeStatusCreate(BaseModel):
    anime_id: int
    status: str


class AnimeStatus(AnimeStatusCreate):
    id: int

    model_config = {"from_attributes": True} 