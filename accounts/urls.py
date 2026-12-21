from django.urls import path

from .views import (
    CompleteOnboardingView,
    FirebaseLoginView,
    LoginView,
    MeView,
    ProfileUpdateView,
    RegisterView,
)

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
    path("firebase-login/", FirebaseLoginView.as_view(), name="firebase-login"),
    path("me/", MeView.as_view(), name="me"),
    path("onboarding/complete/", CompleteOnboardingView.as_view(), name="onboarding-complete"),
    path("profile/", ProfileUpdateView.as_view(), name="profile-update"),
]
