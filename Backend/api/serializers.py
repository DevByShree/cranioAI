from rest_framework import serializers


class ImageUploadSerializer(serializers.Serializer):
    image = serializers.ImageField(max_length=255)

    def validate_image(self, image):
        if image.size > 10 * 1024 * 1024:
            raise serializers.ValidationError("Image must be 10 MB or smaller.")
        if image.content_type not in {"image/jpeg", "image/png", "image/webp"}:
            raise serializers.ValidationError("Upload a JPEG, PNG, or WebP image.")
        width, height = image.image.size
        if width * height > 25_000_000:
            raise serializers.ValidationError("Image dimensions must not exceed 25 megapixels.")
        return image
