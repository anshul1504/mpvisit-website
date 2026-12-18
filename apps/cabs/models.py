from ckeditor.fields import RichTextField
from django.db import models
from django.utils.text import slugify


# ==============================
# VEHICLE CATEGORY
# ==============================
class VehicleCategory(models.Model):
    name = models.CharField(max_length=100)  # Sedan, SUV, Bus
    code = models.CharField(max_length=10)  # SED, SUV, BUS
    slug = models.SlugField(unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


# ==============================
# VEHICLE
# ==============================
class Vehicle(models.Model):

    AC_CHOICES = (
        ("AC", "AC"),
        ("NON-AC", "Non AC"),
    )

    FUEL_CHOICES = (
        ("WITH_FUEL", "With Fuel"),
        ("WITHOUT_FUEL", "Without Fuel"),
    )

    # ------------------------------
    # BASIC INFO
    # ------------------------------
    category = models.ForeignKey(
        VehicleCategory, on_delete=models.CASCADE, related_name="vehicles"
    )

    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, blank=True)

    vehicle_id = models.CharField(max_length=30, unique=True, blank=True)

    cover_image = models.ImageField(upload_to="transport/vehicles/")

    # ------------------------------
    # CAPACITY & TYPE
    # ------------------------------
    seating_capacity = models.PositiveIntegerField()
    luggage_capacity = models.CharField(
        max_length=100, blank=True, help_text="Eg: 2 large bags + 2 small bags"
    )

    ac_type = models.CharField(max_length=10, choices=AC_CHOICES, default="AC")

    # FEATURES / FLAGS
    free_cancellation = models.BooleanField(default=False)

    # DISPLAY HELPERS
    max_passengers = models.PositiveIntegerField(
        null=True, blank=True, help_text="If different from seating capacity"
    )

    # ------------------------------
    # PRICING
    # ------------------------------
    show_price = models.BooleanField(default=False, help_text="OFF = Price on Enquiry")

    price_per_km = models.DecimalField(
        max_digits=8, decimal_places=2, null=True, blank=True
    )

    price_per_day = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True
    )

    minimum_km_per_day = models.PositiveIntegerField(
        default=0, help_text="Minimum chargeable KM per day"
    )

    extra_km_charge = models.DecimalField(
        max_digits=8, decimal_places=2, null=True, blank=True
    )

    extra_hour_charge = models.DecimalField(
        max_digits=8, decimal_places=2, null=True, blank=True
    )

    night_charge_applicable = models.BooleanField(default=False)

    # ------------------------------
    # OPERATIONAL RULES
    # ------------------------------
    fuel_policy = models.CharField(
        max_length=20, choices=FUEL_CHOICES, default="WITH_FUEL"
    )

    driver_included = models.BooleanField(default=True)
    toll_included = models.BooleanField(default=False)
    parking_included = models.BooleanField(default=False)

    # ------------------------------
    # ALLOWED / SUITABLE
    # ------------------------------
    pet_friendly = models.BooleanField(default=False)
    smoking_allowed = models.BooleanField(default=False)

    suitable_for = models.CharField(
        max_length=255,
        blank=True,
        help_text="Eg: Corporate, Wedding, Outstation, Local",
    )

    # ------------------------------
    # CONTENT (EDITOR BASED)
    # ------------------------------
    short_description = RichTextField(blank=True)
    description = RichTextField(blank=True)

    inclusions = RichTextField(blank=True)
    exclusions = RichTextField(blank=True)

    terms_conditions = RichTextField(blank=True)
    cancellation_policy = RichTextField(blank=True)

    # ------------------------------
    # CONTACT
    # ------------------------------
    whatsapp_number = models.CharField(
        max_length=15, blank=True, help_text="WhatsApp number with country code"
    )

    # ------------------------------
    # META
    # ------------------------------
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):

        if not self.slug:
            self.slug = slugify(self.name)

        if not self.vehicle_id:
            prefix = self.category.code.upper()
            last = (
                Vehicle.objects.filter(category=self.category).order_by("-id").first()
            )

            last_no = 0
            if last and last.vehicle_id:
                try:
                    last_no = int(last.vehicle_id.split("-")[-1])
                except:
                    pass

            self.vehicle_id = f"{prefix}-{self.name[:3].upper()}-{last_no + 1:04d}"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.vehicle_id})"


# ==============================
# VEHICLE IMAGE GALLERY
# ==============================
class VehicleImage(models.Model):
    vehicle = models.ForeignKey(
        Vehicle, on_delete=models.CASCADE, related_name="images"
    )
    image = models.ImageField(upload_to="transport/vehicles/gallery/")
    is_primary = models.BooleanField(default=False)

    def __str__(self):
        return self.vehicle.name


from django.conf import settings


class TransportEnquiry(models.Model):

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)

    vehicle = models.ForeignKey(
        Vehicle, on_delete=models.CASCADE, related_name="enquiries"
    )

    travel_date = models.DateField(null=True, blank=True)

    phone = models.CharField(max_length=15)
    message = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user} | {self.vehicle}"
