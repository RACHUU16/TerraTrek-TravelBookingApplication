"""
Map existing Trip rows to seasonal browse categories (no DB fields required).
A trip may appear in multiple seasons when multiple rules match.
"""
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from booking.models import Trip

SUMMER = "summer"
WINTER = "winter"
SPRING = "spring"
RAINY = "rainy"

SEASON_ORDER = (SUMMER, WINTER, SPRING, RAINY)

# (lowercase keywords, frozenset of season ids)
_SEASON_KEYWORDS: list[tuple[tuple[str, ...], frozenset[str]]] = [
    (
        (
            "manali",
            "shimla",
            "spiti",
            "leh",
            "ladakh",
            "auli",
            "gulmarg",
            "srinagar",
            "kashmir",
            "nainital",
            "mussoorie",
            "darjeeling",
            "sikkim",
            "gangtok",
            "tawang",
            "himachal",
            "uttarakhand",
            "arunachal",
        ),
        frozenset({WINTER, SPRING}),
    ),
    (
        (
            "goa",
            "andaman",
            "nicobar",
            "lakshadweep",
            "pondicherry",
            "puducherry",
            "beach",
            "dive",
            "snorkel",
            "maldives",
            "bali",
            "phuket",
            "dubai",
            "abu dhabi",
            "rajasthan",
            "jaisalmer",
            "jodhpur",
            "udaipur",
            "jaipur",
            "desert",
            "safari",
        ),
        frozenset({SUMMER, SPRING}),
    ),
    (
        (
            "kerala",
            "wayanad",
            "munnar",
            "alleppey",
            "alappuzha",
            "thekkady",
            "coorg",
            "kodagu",
            "chikmagalur",
            "western ghats",
            "meghalaya",
            "cherrapunji",
            "sohra",
            "agumbe",
            "konkan",
            "monsoon",
            "backwater",
        ),
        frozenset({RAINY, SPRING}),
    ),
    (
        (
            "ooty",
            "kodaikanal",
            "mahabaleshwar",
            "lonavala",
            "matheran",
            "coonoor",
            "nilgiri",
        ),
        frozenset({SPRING, SUMMER, RAINY}),
    ),
    (
        ("tokyo", "kyoto", "hokkaido", "alps", "swiss", "austria", "norway", "iceland", "canada"),
        frozenset({WINTER, SPRING}),
    ),
    (
        ("paris", "london", "rome", "barcelona", "amsterdam", "europe", "new york", "sydney", "explorer"),
        frozenset({SPRING, SUMMER}),
    ),
]


def _trip_blob(trip: "Trip") -> str:
    parts = (trip.title or "", trip.destination or "", trip.description or "")
    return " ".join(parts).lower()


def infer_seasons_for_trip(trip: "Trip") -> list[str]:
    blob = _trip_blob(trip)
    found: set[str] = set()
    for keywords, seasons in _SEASON_KEYWORDS:
        if any(k in blob for k in keywords):
            found |= seasons
    if not found:
        # Default: mild seasons so every trip is discoverable
        found = {SPRING, SUMMER}
    return [s for s in SEASON_ORDER if s in found]


def category_definitions() -> list[dict[str, str]]:
    """Static hero metadata for season cards."""
    return [
        {
            "id": SUMMER,
            "name": "Summer",
            "tagline": "Sun, coasts, and long bright days",
            "image": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=1200&q=80",
        },
        {
            "id": WINTER,
            "name": "Winter",
            "tagline": "Snow, peaks, and cool getaways",
            "image": "https://images.unsplash.com/photo-1483921020237-2ff51e8e4b22?auto=format&fit=crop&w=1200&q=80",
        },
        {
            "id": SPRING,
            "name": "Spring",
            "tagline": "Mild weather and nature in bloom",
            "image": "https://images.unsplash.com/photo-1490750967868-88aa4486c946?auto=format&fit=crop&w=1200&q=80",
        },
        {
            "id": RAINY,
            "name": "Rainy",
            "tagline": "Monsoon magic, mist, and lush greens",
            "image": "https://images.unsplash.com/photo-1433863448220-78aaa064ff47?auto=format&fit=crop&w=1200&q=80",
        },
    ]
