# Generated manually — seeds 40 TerraTrek package trips (10 aligned per season via keywords).

from __future__ import annotations

import re
from datetime import date, timedelta
from decimal import Decimal
from io import BytesIO

from django.core.files.base import ContentFile
from django.db import migrations

SEED_MARKER = "TerraTrek seeded package"

# (title, destination_csv_4_places, description_snippet, duration_days, price, max_p, image_rgb)
# Keywords chosen so infer_seasons_for_trip places each row in the intended browse season among the four.
PACKAGES: list[tuple[str, str, str, int, str, int, tuple[int, int, int]]] = [
    # —— Summer (beach / desert / warm-city keywords) ——
    (
        "Goa Sunshine Escape",
        "Calangute, Baga, Fort Aguada, Old Goa",
        "Golden beaches, seafood shacks, and sunset cruises along the Konkan coast.",
        4,
        "18999.00",
        14,
        (14, 116, 144),
    ),
    (
        "Andaman Coral Odyssey",
        "Havelock, Neil Island, Port Blair, Baratang",
        "Crystal water, snorkel sessions, and limestone caves in the island chain.",
        6,
        "42999.00",
        12,
        (20, 90, 120),
    ),
    (
        "Rajasthan Desert Royale",
        "Jaisalmer Fort, Sam dunes, Jodhpur Mehrangarh, Jaipur Amber",
        "Camel safaris, palace walks, and pink-city heritage under open skies.",
        7,
        "34999.00",
        16,
        (160, 82, 45),
    ),
    (
        "Dubai Marina & Dunes",
        "Palm Jumeirah, Burj Khalifa, Desert safari, Dubai Marina",
        "Skyline views, dune bashing, and waterfront dining in the UAE hub.",
        5,
        "49999.00",
        10,
        (70, 130, 180),
    ),
    (
        "Lakshadweep Lagoon Retreat",
        "Agatti, Bangaram, Kadmat, Minicoy",
        "Turquoise lagoons, coral walks, and slow island hopping by boat.",
        6,
        "45999.00",
        10,
        (30, 140, 160),
    ),
    (
        "Bali Beach & Temples",
        "Seminyak, Ubud rice terraces, Uluwatu cliff, Nusa Dua",
        "Temple sunsets, spa mornings, and surf-friendly south Bali beaches.",
        6,
        "38999.00",
        14,
        (40, 120, 80),
    ),
    (
        "Pondicherry Heritage Coast",
        "White Town, Promenade, Auroville, Paradise Beach",
        "French lanes, ashram calm, and quiet bay mornings by the Bay of Bengal.",
        4,
        "15999.00",
        16,
        (90, 110, 140),
    ),
    (
        "Konkan Beach Hop",
        "Ganpatipule, Tarkarli, Malvan coast, Ratnagiri lighthouse",
        "Cliff viewpoints, scuba intro, and homestay seafood along the coast.",
        5,
        "17999.00",
        12,
        (50, 100, 130),
    ),
    (
        "Phuket Island Hopping",
        "Patong, Phi Phi day trip, James Bond island, Old Phuket",
        "Long-tail boats, limestone karsts, and night markets by the Andaman.",
        5,
        "36999.00",
        12,
        (10, 100, 120),
    ),
    (
        "Abu Dhabi Icons",
        "Sheikh Zayed Mosque, Louvre Abu Dhabi, Corniche beach, Yas Island",
        "Grand architecture, museum afternoons, and seaside strolls.",
        4,
        "32999.00",
        10,
        (100, 140, 90),
    ),
    # —— Winter (Himalaya / cold keywords) ——
    (
        "Manali White Peaks",
        "Solang Valley, Rohtang Pass, Hadimba Temple, Old Manali",
        "Snow-line cafés, pine forests, and paragliding over the Beas valley.",
        5,
        "21999.00",
        10,
        (180, 200, 220),
    ),
    (
        "Shimla Ridge Winter",
        "Mall Road, Jakhu Temple, Kufri slopes, Mashobra forests",
        "Heritage walks, toy-train vibes, and crisp mountain air on the ridge.",
        4,
        "16999.00",
        14,
        (120, 140, 160),
    ),
    (
        "Leh Ladakh Frozen Circuit",
        "Leh town, Pangong Lake, Nubra dunes, Magnetic Hill",
        "High-altitude lakes, double-hump camels, and starry desert nights.",
        7,
        "39999.00",
        8,
        (100, 120, 150),
    ),
    (
        "Gulmarg Powder Chase",
        "Gondola Phase 2, Apharwat ridge, Drung fall, Tangmarg meadows",
        "Ski-friendly slopes, pine trails, and Kashmiri kahwa by the fire.",
        5,
        "28999.00",
        10,
        (150, 170, 190),
    ),
    (
        "Auli Ski Base Camp",
        "Chair slopes, Joshimath, Gorson bugyal, Tapovan views",
        "Garhwal panoramas, beginner-friendly snow, and ropeway sunrises.",
        5,
        "25999.00",
        10,
        (130, 150, 170),
    ),
    (
        "Spiti Winter Circuit",
        "Kaza, Key Monastery, Tabo caves, Chandratal approach",
        "High-desert monasteries, frozen streams, and quiet village homestays.",
        7,
        "35999.00",
        8,
        (90, 100, 120),
    ),
    (
        "Nainital Lake Chill",
        "Naina Devi, Snow View, Tiffin Top, Bhimtal",
        "Boat mornings, ridge viewpoints, and pine trails around Kumaon lakes.",
        4,
        "14999.00",
        16,
        (60, 90, 110),
    ),
    (
        "Mussoorie Mist Walk",
        "Camel Back Road, Kempty Falls, Gun Hill, Library Bazaar",
        "Cloud-hugged walks, cable-car views, and café-lined colonial lanes.",
        4,
        "13999.00",
        14,
        (80, 100, 120),
    ),
    (
        "Srinagar Winter Houseboats",
        "Dal Lake shikara, Mughal Gardens, Shankaracharya, Hazratbal",
        "Carved walnut suites, kahwa on the deck, and snow-capped Pir Panjal views.",
        5,
        "31999.00",
        10,
        (70, 110, 140),
    ),
    (
        "Sikkim Snow Line",
        "Gangtok MG Marg, Tsomgo Lake, Rumtek Monastery, Nathula viewpoint",
        "High passes, prayer flags, and rhododendron forests in the Eastern Himalaya.",
        6,
        "33999.00",
        10,
        (50, 100, 80),
    ),
    # —— Rainy (Western Ghats / monsoon keywords) ——
    (
        "Kerala Monsoon Backwaters",
        "Alleppey canals, Kumarakom, Marari beach, Vembanad cruise",
        "Houseboat rhythm, toddy shops, and rain-washed coconut groves.",
        5,
        "22999.00",
        12,
        (34, 100, 70),
    ),
    (
        "Wayanad Mist & Coffee",
        "Chembra Peak, Banasura Sagar, Edakkal Caves, Soochipara Falls",
        "Monsoon mist, plantation trails, and jungle-framed viewpoints.",
        4,
        "15999.00",
        14,
        (40, 90, 60),
    ),
    (
        "Munnar Tea Country Rain",
        "Echo Point, Top Station, Attukad Falls, Mattupetty Dam",
        "Tea estates in low cloud, gentle treks, and cool highland air.",
        4,
        "16999.00",
        14,
        (50, 110, 70),
    ),
    (
        "Coorg Monsoon Coffee",
        "Abbey Falls, Raja Seat, Dubare elephants, Talacauvery",
        "Coffee blossom scent, forest drives, and river mist in Kodagu.",
        4,
        "15499.00",
        12,
        (45, 85, 55),
    ),
    (
        "Chikmagalur Baba Budangiri",
        "Mullayanagiri, Hebbe Falls, Kemmangundi, Bhadra backwaters",
        "Peak drives, waterfall hikes, and plantation bungalow stays.",
        5,
        "17499.00",
        12,
        (55, 95, 65),
    ),
    (
        "Meghalaya Living Roots Rain",
        "Cherrapunji bridges, Mawlynnong village, Dawki river, Shillong peak",
        "Living root bridges, crystal river boats, and rolling Khasi hills.",
        6,
        "28999.00",
        10,
        (30, 80, 60),
    ),
    (
        "Agumbe Rainforest Trail",
        "Sunset Point, Barkana Falls, Koodlu Theertha, Someshwara beach",
        "King cobra country walks, canopy drizzle, and coastal sunsets.",
        4,
        "13499.00",
        10,
        (25, 70, 45),
    ),
    (
        "Thekkady Monsoon Wildlife",
        "Periyar boat safari, Gavi trail, spice plantation, Murikkady",
        "Monsoon-green jungle edges, cardamom air, and gentle lake wildlife.",
        4,
        "16499.00",
        12,
        (60, 100, 70),
    ),
    (
        "Kodagu River & Mist",
        "Bylakuppe Golden Temple, Irupu Falls, Kakkabe valley, Nileshwar",
        "Forest streams, Tibetan plates, and misty valley homestays.",
        4,
        "14999.00",
        12,
        (48, 88, 58),
    ),
    (
        "Konkan Monsoon Coast",
        "Devbagh beach, Sindhudurg fort, Amboli ghat, Vengurla rocks",
        "Heavy-sky beaches, fort walks, and ghat mist on the Sahyadri edge.",
        5,
        "14499.00",
        14,
        (35, 75, 95),
    ),
    # —— Spring (hill stations + Europe city keywords) ——
    (
        "Ooty Nilgiri Spring Bloom",
        "Botanical Garden, Ooty Lake, Doddabetta, Coonoor toy train",
        "Mild days, eucalyptus trails, and toy-train whistles in the Nilgiris.",
        4,
        "13999.00",
        16,
        (90, 130, 100),
    ),
    (
        "Kodaikanal Blossom Walk",
        "Kodai Lake, Coaker Walk, Pillar Rocks, Guna Caves",
        "Shola forests, misty viewpoints, and pine-scented evening walks.",
        4,
        "12999.00",
        14,
        (100, 120, 110),
    ),
    (
        "Mahabaleshwar Strawberry Spring",
        "Mapro Garden, Venna Lake, Wilson Point, Pratapgad Fort",
        "Table-land breezes, berry farms, and valley views before the monsoon.",
        3,
        "11999.00",
        16,
        (110, 130, 90),
    ),
    (
        "Lonavala Bhushi Spring",
        "Tiger Point, Karla Caves, Pawna Lake, Rajmachi trek base",
        "Western Ghats green, cave history, and lakeside camping weather.",
        3,
        "9999.00",
        18,
        (95, 115, 85),
    ),
    (
        "Matheran Spring Silence",
        "Panorama Point, Charlotte Lake, Louisa Point, One Tree Hill",
        "Vehicle-free trails, red-soil paths, and sunset hues over the Sahyadri.",
        3,
        "10499.00",
        14,
        (105, 125, 95),
    ),
    (
        "Paris Spring Classics",
        "Eiffel Tower, Louvre Museum, Seine cruise, Montmartre lanes",
        "Café terraces, museum mornings, and soft spring light in the capital.",
        6,
        "89999.00",
        12,
        (120, 100, 140),
    ),
    (
        "London Parks & Thames",
        "Tower Bridge, British Museum, Hyde Park, Covent Garden",
        "Museum rows, riverside walks, and blossom in royal parks.",
        5,
        "84999.00",
        12,
        (110, 110, 130),
    ),
    (
        "Rome Eternal Spring",
        "Colosseum, Vatican Museums, Trastevere, Trevi Fountain",
        "Ancient stones, gelato alleys, and mild evenings in the centro.",
        5,
        "82999.00",
        12,
        (130, 90, 70),
    ),
    (
        "Amsterdam Tulip Season",
        "Keukenhof day trip, Canal cruise, Rijksmuseum, Jordaan cafés",
        "Blooming bulbs, bike lanes, and canal-house reflections in spring.",
        5,
        "79999.00",
        10,
        (80, 120, 160),
    ),
    (
        "Barcelona Spring Coast",
        "Sagrada Familia, Park Güell, Gothic Quarter, Barceloneta beach",
        "Gaudí colours, tapas lanes, and Mediterranean breeze on the boardwalk.",
        5,
        "81999.00",
        12,
        (140, 100, 60),
    ),
]


def _jpeg_bytes(rgb: tuple[int, int, int]) -> bytes:
    from PIL import Image

    buf = BytesIO()
    Image.new("RGB", (900, 560), color=rgb).save(buf, format="JPEG", quality=82)
    return buf.getvalue()


def _slug(title: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return (s[:48] or "trip") + ".jpg"


def seed_forwards(apps, schema_editor):
    Trip = apps.get_model("booking", "Trip")
    Trip.objects.filter(description__contains=SEED_MARKER).delete()

    base = date(2026, 4, 1)
    for i, row in enumerate(PACKAGES):
        title, dest, snippet, days, price, max_p, rgb = row
        start = base + timedelta(days=i * 3)
        end = start + timedelta(days=max(2, days - 1))
        desc = f"{snippet}\n\n— {SEED_MARKER}"
        trip = Trip(
            title=title,
            description=desc,
            destination=dest,
            start_date=start,
            end_date=end,
            price=Decimal(price),
            max_participants=max_p,
        )
        trip.save()
        data = _jpeg_bytes(rgb)
        trip.image.save(_slug(title), ContentFile(data), save=True)


def seed_reverse(apps, schema_editor):
    Trip = apps.get_model("booking", "Trip")
    Trip.objects.filter(description__contains=SEED_MARKER).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("booking", "0003_create_customer_profiles"),
    ]

    operations = [
        migrations.RunPython(seed_forwards, seed_reverse),
    ]
