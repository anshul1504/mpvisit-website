from django.db import models
from django.utils.text import slugify


class ActivityLocation(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class ActivityCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Activity(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True)

    locations = models.ManyToManyField(
        ActivityLocation, related_name="activities", blank=True
    )

    categories = models.ManyToManyField(
        ActivityCategory, related_name="activities", blank=True
    )

    whatsapp_number = models.CharField(
        max_length=15, blank=True, help_text="WhatsApp number with country code"
    )

    cover_image = models.ImageField(upload_to="activities/")
    short_description = models.TextField(blank=True)
    description = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


from django.conf import settings


class ActivityEnquiry(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    activity = models.ForeignKey(
        Activity, on_delete=models.CASCADE, related_name="enquiries"
    )
    phone = models.CharField(max_length=15)
    preferred_date = models.DateField(null=True, blank=True)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} | {self.activity}"
