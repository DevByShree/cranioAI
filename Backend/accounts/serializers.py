from rest_framework import serializers
from .models import UserProfile


class UserProfileSerializer(serializers.ModelSerializer):

    username = serializers.CharField(source="user.username", read_only=True)
    email = serializers.EmailField(source="user.email", read_only=True)

    class Meta:
        model = UserProfile
        fields = [
            "username",
            "email",
            "profile_image",
            "full_name",
            "phone_number",
            "location",
            "about",
        ]

    def validate_profile_image(self, image):
        if image.size > 5 * 1024 * 1024:
            raise serializers.ValidationError("Profile image must be 5 MB or smaller.")
        if image.content_type not in {"image/jpeg", "image/png", "image/webp"}:
            raise serializers.ValidationError("Upload a JPEG, PNG, or WebP image.")
        width, height = image.image.size
        if width * height > 25_000_000:
            raise serializers.ValidationError("Image dimensions must not exceed 25 megapixels.")
        return image
