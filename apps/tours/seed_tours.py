from apps.tours.models import Activity, Destination, TourItinerary, TourPackage

# ===============================
# DESTINATIONS
# ===============================
destinations = {
    "Indore": "indore",
    "Bhopal": "bhopal",
    "Ujjain": "ujjain",
    "Jabalpur": "jabalpur",
    "Khajuraho": "khajuraho",
}

dest_objs = {}
for name, slug in destinations.items():
    dest_objs[name], _ = Destination.objects.get_or_create(
        slug=slug, defaults={"name": name}
    )

# ===============================
# ACTIVITIES
# ===============================
activities = {
    "Heritage": "heritage",
    "Wildlife": "wildlife",
    "Spiritual": "spiritual",
    "Adventure": "adventure",
}

act_objs = {}
for name, slug in activities.items():
    act_objs[name], _ = Activity.objects.get_or_create(
        slug=slug, defaults={"name": name}
    )

# ===============================
# PACKAGES
# ===============================
packages = [
    {
        "title": "Indore Mandu Heritage Tour",
        "destinations": ["Indore"],
        "activities": ["Heritage"],
        "days": 3,
        "nights": 2,
        "price": 8999,
        "overview": "Explore Indore & Mandu heritage.",
        "itinerary": [
            ("Arrival", "Indore sightseeing"),
            ("Mandu Tour", "Jahaz Mahal"),
            ("Departure", "Shopping"),
        ],
    },
    {
        "title": "Ujjain Mahakal Spiritual Yatra",
        "destinations": ["Ujjain"],
        "activities": ["Spiritual"],
        "days": 2,
        "nights": 1,
        "price": 6999,
        "overview": "Mahakaleshwar Jyotirlinga Darshan.",
        "itinerary": [
            ("Arrival", "Evening Aarti"),
            ("Temple Visit", "Kal Bhairav"),
        ],
    },
]

for data in packages:
    package, created = TourPackage.objects.get_or_create(
        title=data["title"],
        defaults={
            "days": data["days"],
            "nights": data["nights"],
            "price": data["price"],
            "overview": data["overview"],
            "cancellation_policy": "Free cancellation before 48 hours",
            "terms_and_conditions": "MP Tourism terms apply",
            "is_active": True,
        },
    )

    package.destinations.set([dest_objs[d] for d in data["destinations"]])
    package.activities.set([act_objs[a] for a in data["activities"]])

    package.save()  # 🔥 tour_id yahin generate hoga

    if created:
        TourItinerary.objects.filter(package=package).delete()
        for i, (title, desc) in enumerate(data["itinerary"], start=1):
            TourItinerary.objects.create(
                package=package, day=i, title=title, description=desc
            )

    print(f"✅ {package.tour_id} | {package.title}")
