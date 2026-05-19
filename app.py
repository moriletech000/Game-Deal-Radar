import os
from flask import Flask, render_template, request
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

# Configuration: external API endpoints
DEALS_API = "https://www.cheapshark.com/api/1.0/deals"
GAME_API = "https://www.cheapshark.com/api/1.0/games"

def fetch_deals(min_price: float = 0, max_price: float = 1000, target_deals: int = 200):
    """Fetch a large set of deals from CheapShark within a price range.
    The CheapShark API paginates results (default 60 per page). This function
    iterates pages until ``target_deals`` items are collected or no more data
    is available.
    Returns a list of dicts with keys: title, sale_price, normal_price,
    savings, thumb, deal_rating, game_id.
    """
    deals: list[dict] = []
    page = 0
    while len(deals) < target_deals:
        # Determine the pageSize for this request – never exceed the remaining needed
        page_size = min(60, target_deals - len(deals))
        params = {
            "storeID": "1",  # Steam store for consistency
            "upperPrice": max_price,
            "lowerPrice": min_price,
            "sortBy": "Deal Rating",
            "pageSize": page_size,
            "pageNumber": page,
        }
        response = requests.get(DEALS_API, params=params, timeout=10)
        response.raise_for_status()
        batch = response.json()
        if not batch:
            break  # No more results
        for d in batch:
            deals.append({
                "title": d.get("title"),
                "sale_price": float(d.get("salePrice", 0)),
                "normal_price": float(d.get("normalPrice", 0)),
                "savings": float(d.get("savings", 0)),
                "thumb": d.get("thumb"),
                "deal_rating": float(d.get("dealRating", 0)),
                "game_id": d.get("gameID"),
            })
        page += 1
    return deals

def enrich_with_genre(deals):
    """Attempt to add a simplistic genre tag using game title keywords.
    This is a placeholder – CheapShark does not expose genre via its API.
    """
    genre_map = {
        "RPG": ["RPG", "Saga", "Chronicles", "Elden", "Dark Souls", "Final Fantasy"],
        "Shooter": ["Shooter", "Call of Duty", "Battlefield", "Halo", "Doom", "Valorant"],
        "Strategy": ["Strategy", "Civilization", "XCOM", "Total War"],
        "Indie": ["Indie", "Super Meat Boy", "Celeste", "Hollow Knight"]
    }
    for deal in deals:
        title = deal["title"].lower()
        assigned = "Other"
        for genre, keywords in genre_map.items():
            if any(kw.lower() in title for kw in keywords):
                assigned = genre
                break
        deal["genre"] = assigned
    return deals

@app.route("/")
def index():
    # Retrieve filter params from query string
    try:
        min_price = float(request.args.get("min_price", 0))
    except ValueError:
        min_price = 0
    try:
        max_price = float(request.args.get("max_price", 1000))
    except ValueError:
        max_price = 1000
    selected_genre = request.args.get("genre", "All")

    deals = fetch_deals(min_price=min_price, max_price=max_price, target_deals=200)
    deals = enrich_with_genre(deals)
    if selected_genre and selected_genre != "All":
        deals = [d for d in deals if d["genre"] == selected_genre]

    # Determine best deals (top 5 by savings percentage)
    best_deals = sorted(deals, key=lambda x: x["savings"], reverse=True)[:5]
    # Unique genres for filter dropdown
    genres = sorted({d["genre"] for d in deals})
    return render_template(
        "dashboard.html",
        deals=deals,
        best_deals=best_deals,
        genres=genres,
        selected_genre=selected_genre,
        min_price=min_price,
        max_price=max_price,
    )

if __name__ == "__main__":
    # Use PORT env var for compatibility with hosting platforms
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
