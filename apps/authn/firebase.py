from rest_framework.authentication import BaseAuthentication
from rest_framework import exceptions
from firebase_admin import auth as fb_auth, initialize_app
from django.contrib.auth import get_user_model

_initialized = False
if not _initialized:
    initialize_app()   # берёт путь к json из GOOGLE_APPLICATION_CREDENTIALS
    _initialized = True

User = get_user_model()

class FirebaseAuthentication(BaseAuthentication):
    """
    Принимаем Firebase ID Token в заголовке Authorization: Bearer <token>.
    Создаём локального пользователя при первом заходе.
    Роли маппим позже из custom claims при необходимости.
    """
    def authenticate(self, request):
        header = request.headers.get("Authorization", "")
        if not header.startswith("Bearer "):
            return None
        token = header.split(" ", 1)[1].strip()
        try:
            decoded = fb_auth.verify_id_token(token, check_revoked=True)
        except Exception:
            raise exceptions.AuthenticationFailed("Invalid Firebase token")

        uid = decoded.get("uid")
        if not uid:
            raise exceptions.AuthenticationFailed("Invalid claims")

        email = decoded.get("email") or ""
        user, _ = User.objects.get_or_create(
            username=f"fb_{uid}",
            defaults={"email": email, "is_active": True},
        )
        return (user, None)
