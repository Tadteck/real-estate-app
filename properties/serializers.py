from rest_framework import serializers

from .models import Property


class PropertySerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source="owner.username", read_only=True)

    class Meta:
        model = Property
        fields = [
            "id",
            "title",
            "description",
            "price",
            "address",
            "city",
            "bedrooms",
            "bathrooms",
            "square_feet",
            "property_type",
            "image_url",
            "is_active",
            "owner",
            "owner_name",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "owner", "owner_name", "created_at", "updated_at"]

