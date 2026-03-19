import httpx
from fastapi import APIRouter, HTTPException
from app.services.opendota import fetch_hero_data

router = APIRouter(prefix="/player", tags=["Player"])

@router.get("/{steam_id}")
async def get_player(steam_id: int):
    url = f"https://api.opendota.com/api/players/{steam_id}"

    async with httpx.AsyncClient() as client:
        response = await client.get(url)

    if response.status_code != 200:
        raise HTTPException(
            status_code=404,
            detail=f"Player with Steam ID {steam_id} not found"
        )

    return response.json()


@router.get("/{steam_id}/heroes")
async def get_most_played_heroes(steam_id: int, limit: int = 10):
    url = f"https://api.opendota.com/api/players/{steam_id}/heroes"

    async with httpx.AsyncClient() as client:
        response = await client.get(url)

    if response.status_code != 200:
        raise HTTPException(
            status_code=404,
            detail=f"Could not fetch heroes for Steam ID {steam_id}"
        )

    hero_stats = response.json()
    hero_stats = sorted(hero_stats, key=lambda h: h.get("games", 0), reverse=True)

    hero_lookup = await fetch_hero_data()

    enriched = []
    for hero in hero_stats[:limit]:
        hero_id = hero["hero_id"]
        meta = hero_lookup.get(hero_id, {})

        img_path = meta.get("img")
        img_url = f"https://cdn.cloudflare.steamstatic.com{img_path}" if img_path else None

        enriched.append({
            "hero_id": hero_id,
            "games": hero.get("games"),
            "win": hero.get("win"),
            "localized_name": meta.get("localized_name"),
            "img": img_url
        })

    return enriched