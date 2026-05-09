from django.contrib.auth.hashers import check_password, make_password
from django.utils import timezone
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken

from .models import User


def _is_django_encoded_password(password_value: str) -> bool:
    return password_value.startswith(("pbkdf2_", "argon2$", "bcrypt$", "scrypt$"))


class UserRegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField(max_length=254)
    password = serializers.CharField(min_length=6, max_length=128, write_only=True)
    description = serializers.CharField(max_length=256, required=False, allow_blank=True)

    def validate_email(self, value: str):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("邮箱已被注册")
        return value

    def create(self, validated_data):
        raw_password = validated_data.pop("password")
        user = User.objects.create(
            **validated_data,
            password=make_password(raw_password),
            last_login=None,
            create_time=timezone.now(),
            update_time=timezone.now(),
        )
        return user


class UserLoginSerializer(serializers.Serializer):
    email = serializers.EmailField(max_length=254)
    password = serializers.CharField(max_length=128, write_only=True)

    def validate(self, attrs):
        email = attrs["email"]
        password = attrs["password"]
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise serializers.ValidationError("账号或密码错误")

        # Compatible with legacy plaintext records in existing `users` table.
        valid = False
        if _is_django_encoded_password(user.password):
            valid = check_password(password, user.password)
        else:
            valid = password == user.password

        if not valid:
            raise serializers.ValidationError("账号或密码错误")

        # Upgrade legacy plaintext password to Django hash on successful login.
        if not _is_django_encoded_password(user.password):
            user.password = make_password(password)

        user.last_login = timezone.now()
        user.update_time = timezone.now()
        user.save(update_fields=["password", "last_login", "update_time"])
        attrs["user"] = user
        return attrs

    @staticmethod
    def build_token_payload(user: User):
        refresh = RefreshToken.for_user(user)
        refresh["username"] = user.username
        refresh["email"] = user.email
        return {
            "access": str(refresh.access_token),
            "refresh": str(refresh),
        }
