from ckeditor.fields import RichTextField
from django.db import models
from django.utils.text import slugify


class HotelFacility(models.Model):
    name = models.CharField(max_length=100)
    icon_class = models.CharField(
        max_length=50, blank=True, help_text="Bootstrap icon class e.g. bi bi-wifi"
    )

    def __str__(self):
        return self.name


# =========================
# CITY (FOR HOTEL ID)
# =========================
class City(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


# =========================
# HOTEL AMENITIES / HIGHLIGHTS
# =========================
class HotelAmenity(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(
        max_length=50, blank=True, help_text="Bootstrap icon class e.g. bi-tv, bi-wifi"
    )
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


# =========================
# HOTEL
# =========================
class Hotel(models.Model):

    PRICE_TYPE_CHOICES = (
        ("fixed", "Fixed Price"),
        ("on_request", "On Request"),
    )

    hotel_id = models.CharField(max_length=30, unique=True, editable=False, blank=True)

    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True)

    city = models.ForeignKey(City, on_delete=models.CASCADE)

    address = models.TextField(blank=True, help_text="Full hotel address")

    cover_image = models.ImageField(upload_to="hotels/cover/", blank=True)

    star_rating = models.PositiveIntegerField(default=3)

    price_type = models.CharField(
        max_length=20, choices=PRICE_TYPE_CHOICES, default="on_request"
    )

    starting_price = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True
    )

    whatsapp_number = models.CharField(max_length=15, blank=True)

    # ✅ MAIN HOTEL DESCRIPTION
    overview = RichTextField(help_text="Main hotel description / introduction")

    # ✅ MULTI SELECT (LIKE PERMISSIONS)
    amenities = models.ManyToManyField(HotelAmenity, blank=True, related_name="hotels")

    PET_POLICY_CHOICES = (
        ("allowed", "Pets Allowed"),
        ("not_allowed", "Pets Not Allowed"),
        ("on_request", "Pets On Request"),
    )

    pets_policy = models.CharField(
        max_length=20,
        choices=PET_POLICY_CHOICES,
        blank=True,
        help_text="Pet policy for this hotel",
    )

    children_policy = RichTextField(
        blank=True, help_text="Policy for children and extra beds"
    )

    # =========================
    # NEW: CANCELLATION POLICY
    # =========================
    cancellation_policy = RichTextField(
        blank=True, help_text="Hotel cancellation rules"
    )

    # =========================
    # NEW: TERMS & CONDITIONS
    # =========================
    terms_conditions = RichTextField(blank=True, help_text="Hotel terms & conditions")

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    facilities = models.ManyToManyField(
        HotelFacility, blank=True, related_name="hotels"
    )

    # =========================
    # HOTEL ID GENERATION
    # =========================
    def generate_hotel_id(self):
        city_code = self.city.slug[:4].upper()

        last = (
            Hotel.objects.filter(
                city=self.city, hotel_id__startswith=f"HTL-{city_code}-"
            )
            .exclude(pk=self.pk)
            .order_by("-hotel_id")
            .first()
        )

        last_num = 0
        if last and last.hotel_id:
            try:
                last_num = int(last.hotel_id.split("-")[-1])
            except ValueError:
                last_num = 0

        return f"HTL-{city_code}-{str(last_num + 1).zfill(5)}"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)

        super().save(*args, **kwargs)

        if not self.hotel_id:
            self.hotel_id = self.generate_hotel_id()
            super().save(update_fields=["hotel_id"])

    def __str__(self):
        return f"{self.hotel_id} | {self.name}"


# =========================
# HOTEL IMAGES
# =========================
class HotelImage(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="hotels/gallery/")

    def __str__(self):
        return f"{self.hotel.name} Image"


# =========================
# HOTEL SUITES / ROOMS
# =========================
class HotelSuite(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name="suites")

    title = models.CharField(max_length=255)
    description = RichTextField()

    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    max_guests = models.PositiveIntegerField(default=2)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.hotel.name} - {self.title}"


from django.conf import settings


# =========================
# HOTEL INQUIRY
# =========================
class HotelInquiry(models.Model):

    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name="inquiries")

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="hotel_inquiries",
    )

    phone = models.CharField(max_length=20)

    check_in = models.DateField()
    check_out = models.DateField()

    guests = models.PositiveIntegerField()

    message = models.TextField(blank=True)

    is_contacted = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Inquiry | {self.hotel.name} | {self.user}"
