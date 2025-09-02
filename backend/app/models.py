from sqlalchemy import Column, Integer, String, Boolean, Float, Text, ForeignKey, Table, UniqueConstraint
from sqlalchemy.orm import relationship

from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    hashed_password = Column(String(128), nullable=False)
    is_active = Column(Boolean, default=True)
    is_admin = Column(Boolean, default=False)

    ratings = relationship("Rating", back_populates="user", cascade="all, delete-orphan")
    anime_statuses = relationship("UserAnimeStatus", back_populates="user", cascade="all, delete-orphan")


anime_genres = Table(
    "anime_genres",
    Base.metadata,
    Column("anime_id", ForeignKey("animes.id", ondelete="CASCADE"), primary_key=True),
    Column("genre_id", ForeignKey("genres.id", ondelete="CASCADE"), primary_key=True),
)

anime_characters = Table(
    "anime_characters",
    Base.metadata,
    Column("anime_id", ForeignKey("animes.id", ondelete="CASCADE"), primary_key=True),
    Column("character_id", ForeignKey("characters.id", ondelete="CASCADE"), primary_key=True),
)


class Anime(Base):
    __tablename__ = "animes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    synopsis = Column(Text)
    episodes = Column(Integer)
    score = Column(Float)
    year = Column(Integer)
    image_url = Column(String(500))
    trailer_url = Column(String(500))

    genres = relationship("Genre", secondary=anime_genres, back_populates="animes")
    characters = relationship("Character", secondary=anime_characters, back_populates="animes")

    ratings = relationship("Rating", back_populates="anime", cascade="all, delete-orphan")


class Genre(Base):
    __tablename__ = "genres"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True, nullable=False)

    animes = relationship("Anime", secondary=anime_genres, back_populates="genres")


class Character(Base):
    __tablename__ = "characters"

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    image_url = Column(String(500))

    animes = relationship("Anime", secondary=anime_characters, back_populates="characters")


class Rating(Base):
    __tablename__ = "ratings"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    anime_id = Column(Integer, ForeignKey("animes.id", ondelete="CASCADE"), nullable=False)
    score = Column(Float, nullable=False)

    user = relationship("User", back_populates="ratings")
    anime = relationship("Anime", back_populates="ratings")


class UserAnimeStatus(Base):
    __tablename__ = "user_anime_statuses"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    anime_id = Column(Integer, ForeignKey("animes.id", ondelete="CASCADE"), nullable=False)
    status = Column(String(20), nullable=False)

    user = relationship("User", back_populates="anime_statuses")
    anime = relationship("Anime")

    __table_args__ = (UniqueConstraint("user_id", "anime_id", name="uix_user_anime"),) 