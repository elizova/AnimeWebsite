from typing import List, cast, Optional

import httpx
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
import time

from . import models, schemas, crud, security
from .database import engine, Base
from .dependencies import get_db, get_current_active_user, get_current_admin_user, get_current_user

app = FastAPI(title="Anime CRUD API", version="0.1.0")


@app.on_event("startup")
async def on_startup() -> None:
    retries = 10
    delay = 2
    for attempt in range(1, retries + 1):
        try:
            Base.metadata.create_all(bind=engine)
            break
        except Exception as ex:
            if attempt == retries:
                raise
            print(f"[startup] Database unavailable ({ex}). Retry {attempt}/{retries} in {delay}s")
            time.sleep(delay)


@app.post("/signup", response_model=schemas.Token, status_code=201)
def signup(user_in: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_username(db, user_in.username)
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    user = crud.create_user(db, user_in)
    access_token = security.create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}


@app.post("/token", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = crud.get_user_by_username(db, form_data.username)
    if not user or not security.verify_password(form_data.password, cast(str, user.hashed_password)):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect username or password")
    access_token = security.create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}


@app.get("/animes", response_model=List[schemas.Anime])
def read_animes(title: Optional[str] = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_animes(db, title, skip, limit)


@app.get("/animes/top", response_model=List[schemas.Anime])
def read_top_animes(limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_top_animes(db, limit)


@app.get("/animes/{anime_id}", response_model=schemas.Anime)
def read_anime(anime_id: int, db: Session = Depends(get_db)):
    db_anime = crud.get_anime(db, anime_id)
    if db_anime is None:
        raise HTTPException(status_code=404, detail="Anime not found")
    return db_anime


@app.get("/animes/{anime_id}/characters", response_model=List[schemas.Character])
def read_anime_characters(anime_id: int, db: Session = Depends(get_db)):
    anime = crud.get_anime(db, anime_id)
    if anime is None:
        raise HTTPException(status_code=404, detail="Anime not found")
    return anime.characters


@app.post("/animes", response_model=schemas.Anime, status_code=201)
def create_anime(anime_in: schemas.AnimeCreate, db: Session = Depends(get_db), _: models.User = Depends(get_current_admin_user)):
    if crud.get_anime(db, anime_in.id):
        raise HTTPException(status_code=400, detail="Anime already exists")
    return crud.create_anime(db, anime_in)


@app.put("/animes/{anime_id}", response_model=schemas.Anime)
def update_anime(anime_id: int, anime_in: schemas.AnimeUpdate, db: Session = Depends(get_db), _: models.User = Depends(get_current_admin_user)):
    db_anime = crud.get_anime(db, anime_id)
    if db_anime is None:
        raise HTTPException(status_code=404, detail="Anime not found")
    return crud.update_anime(db, db_anime, anime_in)


@app.delete("/animes/{anime_id}", status_code=204)
def delete_anime(anime_id: int, db: Session = Depends(get_db), _: models.User = Depends(get_current_admin_user)):
    db_anime = crud.get_anime(db, anime_id)
    if db_anime is None:
        raise HTTPException(status_code=404, detail="Anime not found")
    crud.delete_anime(db, db_anime)


JIKAN_BASE_URL = "https://api.jikan.moe/v4"


@app.post("/import/{mal_id}", response_model=schemas.Anime, status_code=201)
def import_anime_from_jikan(mal_id: int, db: Session = Depends(get_db), _: models.User = Depends(get_current_admin_user)):
    if crud.get_anime(db, mal_id):
        raise HTTPException(status_code=400, detail="Anime already exists in DB")
    url = f"{JIKAN_BASE_URL}/anime/{mal_id}"
    try:
        resp = httpx.get(url, timeout=10)
        resp.raise_for_status()
    except httpx.HTTPError as e:
        raise HTTPException(status_code=502, detail=f"Failed to fetch anime from Jikan: {e}")
    data = resp.json().get("data")
    if not data:
        raise HTTPException(status_code=404, detail="Anime not found in Jikan")

    genre_names = [g.get("name") for g in data.get("genres", []) if g.get("name")]

    anime_in = schemas.AnimeCreate(
        id=data.get("mal_id"),
        title=data.get("title"),
        synopsis=data.get("synopsis"),
        episodes=data.get("episodes"),
        score=data.get("score"),
        year=data.get("year"),
        image_url=(data.get("images", {}) or {}).get("jpg", {}).get("image_url"),
        trailer_url=(data.get("trailer", {}) or {}).get("url"),
        genres=genre_names,
    )

    try:
        char_resp = httpx.get(f"{JIKAN_BASE_URL}/anime/{mal_id}/characters", timeout=10)
        char_resp.raise_for_status()
        char_data = char_resp.json().get("data", [])
        anime_in.characters = [item.get("character", {}).get("name") for item in char_data if item.get("character")]
    except httpx.HTTPError:
        pass

    return crud.create_anime(db, anime_in)


@app.get("/me", response_model=schemas.User)
def read_users_me(current_user: models.User = Depends(get_current_active_user)):
    return current_user


@app.post("/list", response_model=schemas.AnimeStatus)
def add_to_list(
    payload: schemas.AnimeStatusCreate,
    db: Session = Depends(get_db),
    user: models.User = Depends(get_current_active_user),
):
    anime = crud.get_anime(db, payload.anime_id)
    if anime is None:
        raise HTTPException(status_code=404, detail="Anime not found")
    try:
        rel = crud.add_or_update_status(db, user, anime, payload.status)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return rel


@app.get("/list", response_model=List[schemas.AnimeStatus])
def get_my_list(
    status: Optional[str] = None,
    db: Session = Depends(get_db),
    user: models.User = Depends(get_current_active_user),
):
    return crud.get_user_statuses(db, user, status)



@app.put("/users/{username}/promote", response_model=schemas.User)
def promote_user(username: str, db: Session = Depends(get_db), _: models.User = Depends(get_current_admin_user)):
    user = crud.promote_user(db, username)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@app.get("/users", response_model=List[schemas.User])
def list_users(db: Session = Depends(get_db), _: models.User = Depends(get_current_admin_user)):
    return db.query(models.User).all() 