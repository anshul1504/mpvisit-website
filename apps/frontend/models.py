from django.core.exceptions import ValidationError
from django.db import models


class WebsiteInfo(models.Model):
    site_name = models.CharField(max_length=100, default="TripRex")
    site_title = models.CharField(max_length=200)
    site_description = models.TextField(blank=True)
    site_keywords = models.TextField(blank=True)

    logo = models.ImageField(upload_to="website/logo/", blank=True, null=True)
    logo2 = models.ImageField(upload_to="website/logo/", blank=True, null=True)
    favicon = models.ImageField(upload_to="website/favicon/", blank=True, null=True)
    barcode = models.ImageField(upload_to="website/barcode/", blank=True, null=True)

    email = models.EmailField()
    phone = models.CharField(max_length=20)
    phone2 = models.CharField(max_length=20, blank=True)
    address = models.TextField()

    facebook_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)

    announcement_text = models.TextField(blank=True)
    announcement_link = models.URLField(blank=True)
    announcement_link_text = models.CharField(max_length=50, blank=True)

    newsletter_title = models.CharField(max_length=200, blank=True)
    newsletter_description = models.TextField(blank=True)

    footer_text = models.TextField(blank=True)

    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.TextField(blank=True)
    meta_keywords = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        if not self.pk and WebsiteInfo.objects.exists():
            raise ValidationError("Only one WebsiteInfo instance allowed")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.site_name


class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Newsletter Subscriber"
        verbose_name_plural = "Newsletter Subscribers"

    def __str__(self):
        return self.email


class ContactEnquiry(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


from django.db import models


class Gallery(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to="gallery/")
    location = models.CharField(max_length=80, blank=True, db_index=True, help_text="e.g. Ujjain, Pachmarhi - used for the gallery filter")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


from django.db import models


class HomeAbout(models.Model):
    # Text content
    tag = models.CharField(max_length=50, default="About Us")
    heading = models.CharField(max_length=200)
    description = models.TextField()

    # Media
    about_image = models.ImageField(upload_to="home/about/")
    vector_image = models.ImageField(upload_to="home/about/", blank=True)

    # Experience box
    years_experience = models.PositiveIntegerField(default=5)
    experience_text = models.CharField(max_length=100, default="Years of experience")

    # Video
    video_url = models.URLField(blank=True)

    def __str__(self):
        return self.heading


class HomeFacility(models.Model):
    title = models.CharField(max_length=100)
    icon = models.ImageField(upload_to="home/facility/")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class HomeCounter(models.Model):
    title = models.CharField(max_length=50)
    value = models.CharField(max_length=10)  # 3.5, 99.5
    suffix = models.CharField(max_length=5, default="+")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class FeatureSection(models.Model):
    tag = models.CharField(max_length=50, default="Who We Are")
    heading = models.CharField(max_length=200, default="Why TripRex Is Best")
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.heading


class Feature(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.ImageField(upload_to="features/icons/", blank=True, null=True)

    is_secondary = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


from django.db import models


class HomeActivitySection(models.Model):
    tag = models.CharField(max_length=50, default="What We Do")
    heading = models.CharField(max_length=200)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return "Activities Section (Home)"


class HomeActivitySlider(models.Model):
    section = models.ForeignKey(
        HomeActivitySection, related_name="sliders", on_delete=models.CASCADE
    )
    image = models.ImageField(upload_to="home/activities/slider/")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"Slider {self.order}"


class HomeActivityTab(models.Model):
    section = models.ForeignKey(
        HomeActivitySection, related_name="tabs", on_delete=models.CASCADE
    )
    title = models.CharField(max_length=100)
    icon = models.ImageField(upload_to="home/activities/icons/", blank=True)

    content_heading = models.CharField(max_length=200)
    description = models.TextField()

    video_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class HomeActivityPoint(models.Model):
    tab = models.ForeignKey(
        HomeActivityTab, related_name="points", on_delete=models.CASCADE
    )
    text = models.CharField(max_length=150)

    def __str__(self):
        return self.text


from django.db import models


class TeamSection(models.Model):
    tag = models.CharField(max_length=50, default="Tour Guide")
    heading = models.CharField(max_length=200, default="Our Travel Guide")
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return "Home Team Section"


class TeamMember(models.Model):
    section = models.ForeignKey(
        TeamSection, related_name="members", on_delete=models.CASCADE
    )

    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100, default="Tour Guide")

    image = models.ImageField(upload_to="home/teams/")
    bg_image = models.ImageField(upload_to="home/teams/bg/", blank=True, null=True)

    instagram = models.URLField(blank=True)
    pinterest = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    facebook = models.URLField(blank=True)

    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.name


from django.db import models


class TermsAndConditions(models.Model):
    title = models.CharField(max_length=200, default="Terms & Conditions")
    content = models.TextField()
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(
        auto_now=True, null=True, blank=True  # 🔥 VERY IMPORTANT
    )

    def __str__(self):
        return self.title


class HomeBannerSection(models.Model):
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return "Home Banner Section"


class HomeBannerSlide(models.Model):
    section = models.ForeignKey(
        HomeBannerSection, related_name="slides", on_delete=models.CASCADE
    )

    country = models.CharField(max_length=100)
    heading = models.CharField(max_length=200)
    subheading = models.TextField(blank=True)

    background_image = models.ImageField(upload_to="home/banner/")

    button_text = models.CharField(max_length=50, default="Book A Trip")
    button_url = models.CharField(max_length=200, default="/packages/")

    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.heading


class HomeFacilitySection(models.Model):
    tag = models.CharField(max_length=50, default="Our Facility")
    heading = models.CharField(max_length=200)

    right_image = models.ImageField(upload_to="home/facility/", blank=True, null=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.heading


class HomeFacilitySlide(models.Model):
    section = models.ForeignKey(
        HomeFacilitySection, related_name="slides", on_delete=models.CASCADE
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to="home/facility/")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)


class HomeFacilityPoint(models.Model):
    slide = models.ForeignKey(
        HomeFacilitySlide, related_name="points", on_delete=models.CASCADE
    )

    text = models.CharField(max_length=200)

    def __str__(self):
        return self.text


class HomeDealSection(models.Model):
    tag = models.CharField(max_length=50, default="Hurry Up")
    heading = models.CharField(max_length=200, default="Phenomenal Deals Offered")
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.heading


class HomeDeal(models.Model):
    section = models.ForeignKey(
        HomeDealSection, related_name="deals", on_delete=models.CASCADE
    )

    title = models.CharField(max_length=100)  # Savings worldwide / Couple Tour
    subtitle = models.CharField(max_length=200, blank=True)  # 4 Days In Switzerland
    discount_text = models.CharField(max_length=50, blank=True)  # 20% Off / 50% Off
    description = models.CharField(max_length=200, blank=True)

    image = models.ImageField(upload_to="home/deals/")
    button_text = models.CharField(max_length=50, default="Book Now")
    button_url = models.CharField(max_length=200, default="/packages/")

    style = models.CharField(
        max_length=20,
        choices=[
            ("one", "Card One"),
            ("two", "Card Two"),
            ("three", "Card Three"),
            ("four", "Card Four"),
        ],
    )

    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


from django.db import models


class Review(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100, blank=True)
    message = models.TextField()
    rating = models.PositiveSmallIntegerField(default=5)
    image = models.ImageField(upload_to="reviews/", blank=True, null=True)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} ({self.rating}⭐)"


# apps/frontend/models.py

from django.db import models

from apps.tours.models import Destination


class WhiteLabelItinerary(models.Model):
    FILE_TYPE_CHOICES = (
        ("pdf", "PDF"),
        ("docx", "Word"),
    )

    title = models.CharField(max_length=255)

    destination = models.ForeignKey(
        Destination, on_delete=models.CASCADE, null=True, blank=True
    )

    file = models.FileField(upload_to="white_label_itineraries/")

    file_type = models.CharField(max_length=10, choices=FILE_TYPE_CHOICES)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
