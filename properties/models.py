from django.db import models
from django.contrib.auth import get_user_model


User = get_user_model()


class Property(models.Model):
    RESIDENTIAL = "residential"
    COMMERCIAL = "commercial"
    LAND = "land"

    PROPERTY_TYPE_CHOICES = [
        (RESIDENTIAL, "Residential"),
        (COMMERCIAL, "Commercial"),
        (LAND, "Land"),
    ]

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="properties",
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    bedrooms = models.PositiveIntegerField(default=0)
    bathrooms = models.PositiveIntegerField(default=0)
    square_feet = models.PositiveIntegerField(default=0)
    property_type = models.CharField(
        max_length=20,
        choices=PROPERTY_TYPE_CHOICES,
        default=RESIDENTIAL,
    )
    image_url = models.URLField(
        blank=True,
        help_text="Public URL to a property image (e.g. from S3).",
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.title} - {self.city}"

