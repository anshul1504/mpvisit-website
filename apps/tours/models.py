from ckeditor.fields import RichTextField
from django.conf import settings
from django.db import models
from django.utils.text import slugify


class Destination(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    banner_title = models.CharField(max_length=200, blank=True)
    description = RichTextField(blank=True)

    population = models.CharField(max_length=100, blank=True)
    capital_city = models.CharField(max_length=100, blank=True)
    language = models.CharField(max_length=100, blank=True)
    currency = models.CharField(max_length=100, blank=True)

    image = models.ImageField(upload_to="destinations/", blank=True)

    # 🔥 BULLET POINTS (NO JSON)
    bullet_1 = models.CharField(max_length=255, blank=True)
    bullet_2 = models.CharField(max_length=255, blank=True)
    bullet_3 = models.CharField(max_length=255, blank=True)
    bullet_4 = models.CharField(max_length=255, blank=True)
    bullet_5 = models.CharField(max_length=255, blank=True)

    banner_title2 = models.CharField(max_length=200, blank=True)
    description2 = RichTextField(blank=True)

    # 🔥 CITY GALLERY (NO LOCATION)
    gallery_image_1 = models.ImageField(upload_to="destinations/gallery/", blank=True)
    gallery_image_2 = models.ImageField(upload_to="destinations/gallery/", blank=True)
    gallery_image_3 = models.ImageField(upload_to="destinations/gallery/", blank=True)
    gallery_image_4 = models.ImageField(upload_to="destinations/gallery/", blank=True)
    gallery_image_5 = models.ImageField(upload_to="destinations/gallery/", blank=True)
    gallery_image_6 = models.ImageField(upload_to="destinations/gallery/", blank=True)

    # 🔥 FEATURE IMAGES (LAST TWO)
    feature_image_1 = models.ImageField(upload_to="destinations/features/", blank=True)
    feature_image_2 = models.ImageField(upload_to="destinations/features/", blank=True)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class DestinationGallery(models.Model):
    destination = models.ForeignKey(
        Destination, on_delete=models.CASCADE, related_name="galleries"
    )
    location_title = models.CharField(max_length=100)
    image = models.ImageField(upload_to="destinations/gallery/")

    def __str__(self):
        return f"{self.destination.name} - {self.location_title}"


class Activity(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


class TourPackage(models.Model):
    PRICE_TYPE_CHOICES = (
        ("fixed", "Fixed Price"),
        ("on_request", "On Request"),
    )

    tour_id = models.CharField(
        max_length=30,
        unique=True,
        editable=False,
        null=True,
        blank=True
    )


    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True)

    cover_image = models.ImageField(upload_to="tours/packages/", blank=True)

    destinations = models.ManyToManyField(Destination)
    activities = models.ManyToManyField(Activity)
    gallery_images = models.ManyToManyField(
        "TourImage", blank=True, related_name="packages"
    )

    days = models.PositiveIntegerField()
    nights = models.PositiveIntegerField()

    price_type = models.CharField(
        max_length=20, choices=PRICE_TYPE_CHOICES, default="fixed"
    )
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    compare_price = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True
    )
    show_price = models.BooleanField(default=True)

    whatsapp_number = models.CharField(max_length=15, blank=True)

    overview = RichTextField()
    included = RichTextField(blank=True)
    excluded = RichTextField(blank=True)
    highlights = RichTextField(blank=True)

    terms_and_conditions = RichTextField(blank=True)
    cancellation_policy = RichTextField()

    itinerary_file = models.FileField(upload_to="tours/itineraries/", blank=True)
    map_embed_url = models.TextField(blank=True)

    offer_text = models.CharField(max_length=255, blank=True)
    offer_image = models.ImageField(upload_to="tours/offers/", blank=True)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # =========================
    # DESTINATION WISE TOUR ID
    # =========================
    def generate_tour_id(self):
        dest = self.destinations.first()
        if not dest:
            return None

        code = dest.slug[:4].upper()

        last = (
            TourPackage.objects.filter(
                destinations=dest, tour_id__startswith=f"MP-{code}-"
            )
            .exclude(pk=self.pk)
            .order_by("-tour_id")
            .first()
        )

        last_num = 0
        if last and last.tour_id:
            try:
                last_num = int(last.tour_id.split("-")[-1])
            except ValueError:
                last_num = 0

        return f"MP-{code}-{str(last_num + 1).zfill(5)}"


    def __str__(self):
        return f"{self.tour_id or 'NO-ID'} | {self.title}"


class TourImage(models.Model):
    image = models.ImageField(upload_to="tours/gallery/")

    def __str__(self):
        return f"Image {self.id}"


class TourItinerary(models.Model):
    package = models.ForeignKey(
        TourPackage, on_delete=models.CASCADE, related_name="itineraries"
    )
    day = models.PositiveIntegerField()
    title = models.CharField(max_length=255)
    description = RichTextField()

    class Meta:
        ordering = ["day"]

    def __str__(self):
        return f"{self.package.title} - Day {self.day}"


class TourEnquiry(models.Model):
    package = models.ForeignKey(TourPackage, on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.package.title} - {self.email}"


class ItineraryDownloadLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    package = models.ForeignKey(TourPackage, on_delete=models.CASCADE)
    downloaded_at = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)

    def __str__(self):
        return f"{self.user} - {self.package.tour_id}"
