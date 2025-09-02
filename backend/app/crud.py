from sqlalchemy.orm import Session, selectinload
from typing import Optional, List
from sqlalchemy import desc, nullslast

from . import models, schemas, security

VALID_STATUSES = {"watched", "watching", "planned", "dropped"}

def get_user_by_username(db: Session, username: str) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.username == username).first()


def create_user(db: Session, user_in: schemas.UserCreate) -> models.User:
    hashed_pw = security.get_password_hash(user_in.password)
    db_user = models.User(username=user_in.username, hashed_password=hashed_pw)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_anime(db: Session, anime_id: int) -> Optional[models.Anime]:
    return db.query(models.Anime).filter(models.Anime.id == anime_id).first()


def get_animes(db: Session, title: Optional[str] = None, skip: int = 0, limit: int = 100) -> List[models.Anime]:
    q = db.query(models.Anime)
    if title:
        q = q.filter(models.Anime.title.ilike(f"%{title}%"))
    return (
        q.options(selectinload(models.Anime.genres), selectinload(models.Anime.characters))
         .offset(skip)
         .limit(limit)
         .all()
    )


def get_top_animes(db: Session, limit: int = 100) -> List[models.Anime]:
    return (
        db.query(models.Anime)
        .filter(models.Anime.score.is_not(None))
        .options(selectinload(models.Anime.genres), selectinload(models.Anime.characters))
        .order_by(nullslast(desc(models.Anime.score)))
        .limit(limit)
        .all()
    )


def create_anime(db: Session, anime_in: schemas.AnimeCreate) -> models.Anime:
    db_anime = models.Anime(
        id=anime_in.id,
        title=anime_in.title,
        synopsis=anime_in.synopsis,
        episodes=anime_in.episodes,
        score=anime_in.score,
        year=anime_in.year,
        image_url=anime_in.image_url,
        trailer_url=anime_in.trailer_url,
    )

    for g_name in anime_in.genres or []:
        genre = get_or_create_genre(db, g_name)
        db_anime.genres.append(genre)

    for ch_name in anime_in.characters or []:
        char = get_or_create_character(db, ch_name)
        db_anime.characters.append(char)

    db.add(db_anime)
    db.commit()
    db.refresh(db_anime)
    return db_anime


def update_anime(db: Session, db_anime: models.Anime, anime_in: schemas.AnimeUpdate) -> models.Anime:
    for field, value in anime_in.dict(exclude_unset=True).items():
        setattr(db_anime, field, value)
    db.commit()
    db.refresh(db_anime)
    return db_anime


def delete_anime(db: Session, db_anime: models.Anime):
    db.delete(db_anime)
    db.commit()


def get_or_create_genre(db: Session, name: str) -> models.Genre:
    genre = db.query(models.Genre).filter(models.Genre.name == name).first()
    if not genre:
        genre = models.Genre(name=name)
        db.add(genre)
        db.commit()
        db.refresh(genre)
    return genre


def get_or_create_character(db: Session, name: str, image_url: str | None = None) -> models.Character:
    char = db.query(models.Character).filter(models.Character.name == name).first()
    if not char:
        char = models.Character(name=name, image_url=image_url)
        db.add(char)
        db.commit()
        db.refresh(char)
    return char


def add_or_update_status(db: Session, user: models.User, anime: models.Anime, status: str) -> models.UserAnimeStatus:
    if status not in VALID_STATUSES:
        raise ValueError("Invalid status")
    rel = (
        db.query(models.UserAnimeStatus)
        .filter(models.UserAnimeStatus.user_id == user.id, models.UserAnimeStatus.anime_id == anime.id)
        .first()
    )
    if rel:
        setattr(rel, "status", status)
    else:
        rel = models.UserAnimeStatus(user_id=user.id, anime_id=anime.id, status=status)
        db.add(rel)
    db.commit()
    db.refresh(rel)
    return rel


def get_user_statuses(db: Session, user: models.User, status: Optional[str] = None):
    q = db.query(models.UserAnimeStatus).filter(models.UserAnimeStatus.user_id == user.id)
    if status:
        q = q.filter(models.UserAnimeStatus.status == status)
    return q.all()



def promote_user(db: Session, username: str) -> Optional[models.User]:
    user = get_user_by_username(db, username)
    if user:
        setattr(user, "is_admin", True)
        db.commit()
        db.refresh(user)
    return user 