import os

import firebase_admin
from django.conf import settings
from firebase_admin import auth as firebase_auth
from firebase_admin import credentials

_app = None


class FirebaseNotConfigured(Exception):
    pass


def _get_app():
    global _app
    if _app is not None:
        return _app

    path = settings.FIREBASE_SERVICE_ACCOUNT_PATH
    if not os.path.exists(path):
        raise FirebaseNotConfigured(
            f"Firebase service account file not found at {path}. Download it from the "
            "Firebase console (Project Settings > Service Accounts > Generate new private "
            "key) and place it there, or set FIREBASE_SERVICE_ACCOUNT_PATH in .env."
        )

    _app = firebase_admin.initialize_app(credentials.Certificate(path))
    return _app


def verify_phone_id_token(id_token):
    """Verifies a Firebase Auth ID token and returns the phone number it
    proves ownership of. Raises on an invalid/expired token or a token that
    has no verified phone number (e.g. email/password sign-in)."""
    decoded = firebase_auth.verify_id_token(id_token, app=_get_app())
    phone_number = decoded.get('phone_number')
    if not phone_number:
        raise ValueError('This token has no verified phone number.')
    return phone_number
