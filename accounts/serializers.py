from rest_framework import serializers

from .models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "full_name",
            "phone_number",
            "email",
            "community",
            "profile_picture",
            "has_completed_onboarding",
            "date_joined",
        ]


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ["full_name", "phone_number", "email", "password"]

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class LoginSerializer(serializers.Serializer):
    phone_number = serializers.CharField()
    password = serializers.CharField(write_only=True)


class FirebaseLoginSerializer(serializers.Serializer):
    id_token = serializers.CharField(write_only=True)
    # Only required the first time a phone number logs in (i.e. this is
    # effectively also the signup path for phone+OTP accounts).
    full_name = serializers.CharField(required=False, allow_blank=True)


class ProfileUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["full_name", "community", "profile_picture"]
        extra_kwargs = {
            "full_name": {"required": False},
            "community": {"required": False},
            "profile_picture": {"required": False},
        }
