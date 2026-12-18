from django.core.management.base import BaseCommand

from apps.hotels.models import Hotel


class Command(BaseCommand):
    help = "Seed dummy hotels data"

    def handle(self, *args, **kwargs):

        hotels_data = [
            {
                "name": "Sayaji Hotel Indore",
                "city": "Indore",
                "address": "Vijay Nagar, Indore",
                "price_per_night": 4200,
                "rating": 4.5,
            },
            {
                "name": "Taj Usha Kiran Palace",
                "city": "Gwalior",
                "address": "Jayaji Chowk, Gwalior",
                "price_per_night": 9500,
                "rating": 4.8,
            },
            {
                "name": "Jehan Numa Palace",
                "city": "Bhopal",
                "address": "Shyamla Hills, Bhopal",
                "price_per_night": 7800,
                "rating": 4.6,
            },
            {
                "name": "Radisson Jabalpur",
                "city": "Jabalpur",
                "address": "Civil Lines, Jabalpur",
                "price_per_night": 5600,
                "rating": 4.4,
            },
            {
                "name": "Hotel Clarks Khajuraho",
                "city": "Khajuraho",
                "address": "Near Western Group of Temples",
                "price_per_night": 6100,
                "rating": 4.3,
            },
            {
                "name": "MP Tourism Resort Pachmarhi",
                "city": "Pachmarhi",
                "address": "Pachmarhi Cantt",
                "price_per_night": 3500,
                "rating": 4.2,
            },
        ]

        created_count = 0

        for data in hotels_data:
            hotel, created = Hotel.objects.get_or_create(
                name=data["name"], defaults=data
            )
            if created:
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f"✅ Created: {hotel.name}"))
            else:
                self.stdout.write(
                    self.style.WARNING(f"⚠️ Already exists: {hotel.name}")
                )

        self.stdout.write(
            self.style.SUCCESS(
                f"\n🎉 Seeding completed. New hotels added: {created_count}"
            )
        )
