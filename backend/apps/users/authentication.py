from rest_framework import exceptions
from rest_framework_simplejwt.authentication import JWTAuthentication

from .models import User


class UsersTableJWTAuthentication(JWTAuthentication):
    """
    Authenticate JWT tokens against the custom `users` table
    instead of Django's default auth_user table.
    """

    def get_user(self, validated_token):
        try:
            user_id = validated_token["user_id"]
        except KeyError as exc:
            raise exceptions.AuthenticationFailed("Token contained no recognizable user identification") from exc

        try:
            return User.objects.get(id=user_id)
        except User.DoesNotExist as exc:
            raise exceptions.AuthenticationFailed("User not found", code="user_not_found") from exc
