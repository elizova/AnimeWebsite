import time
from typing import List

import httpx
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app import schemas, crud

JIKAN_BASE_URL = "https://api.jikan.moe/v4"
REQUESTS_PER_SECOND = 2


def fetch_page(page: int) -> List[dict]:
    url = f"{JIKAN_BASE_URL}/anime?page={page}"
    resp = httpx.get(url, timeout=20)
    resp.raise_for_status()
    return resp.json().get("data", [])


def main() -> None:
    db: Session = SessionLocal()
    page = 1
    imported = 0
    while True:
        try:
            data_list = fetch_page(page)
        except httpx.HTTPStatusError as e:
            print(f"HTTP error on page {page}: {e}")
            break
        if not data_list:
            break
        for data in data_list:
            mal_id = data.get("mal_id")
            title = data.get("title")
            if mal_id is None or title is None:
                continue
            if crud.get_anime(db, mal_id):
                continue
            genres = [g.get("name") for g in data.get("genres", []) if g.get("name")]
            anime_in = schemas.AnimeCreate(
                id=int(mal_id),
                title=str(title),
                synopsis=data.get("synopsis"),
                episodes=data.get("episodes"),
                score=data.get("score"),
                year=data.get("year"),
                image_url=(data.get("images", {}).get("jpg", {}) or {}).get("image_url"),
                trailer_url=(data.get("trailer", {}) or {}).get("url"),
                genres=genres,
            )
            crud.create_anime(db, anime_in)
            imported += 1
        print(f"Imported page {page}, total animes: {imported}")
        page += 1
        time.sleep(1 / REQUESTS_PER_SECOND)
    db.close()
    print("Imported", imported)


if __name__ == "__main__":
    main() 