from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from .models import User


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    model = User
    ordering = ["-date_joined"]
    list_display = ("phone_number", "full_name", "email", "has_completed_onboarding", "is_staff", "date_joined")
    search_fields = ("phone_number", "full_name", "email")
    list_filter = ("is_staff", "is_active", "has_completed_onboarding")

    fieldsets = (
        (None, {"fields": ("phone_number", "password")}),
        ("Personal info", {"fields": ("full_name", "email")}),
        ("Onboarding", {"fields": ("has_completed_onboarding",)}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
    )
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("phone_number", "full_name", "email", "password1", "password2"),
            },
        ),
    )
    readonly_fields = ("date_joined",)
