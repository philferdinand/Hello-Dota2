import httpx

async def fetch_hero_data():
    url = "https://api.opendota.com/api/heroes"
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
    response.raise_for_status()
    heroes = response.json()

    # Convert list to dict for fast lookup
    hero_lookup = {h["id"]: h for h in heroes}
    return hero_lookup