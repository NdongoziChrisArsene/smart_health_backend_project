from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


from django.contrib.auth.models import UserManager


class CustomUserManager(UserManager):
    def create_user(self, username, email=None, password=None, **extra_fields):
        # Ensure a unique email for users created in tests or without explicit email
        if not email:
            email = f"{username}@example.com"
        return super().create_user(username, email, password, **extra_fields)


class User(AbstractUser):
    ROLE_PATIENT = "patient"
    ROLE_DOCTOR = "doctor"
    ROLE_ADMIN = "admin"

    ROLE_CHOICES = (
        (ROLE_PATIENT, "Patient"),
        (ROLE_DOCTOR, "Doctor"),
        (ROLE_ADMIN, "Admin"),
    )

    email = models.EmailField(_("email address"), unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=ROLE_PATIENT)
    phone = models.CharField(max_length=20, blank=True)
    address = models.CharField(max_length=255, blank=True)

    REQUIRED_FIELDS = ["email"]

    objects = CustomUserManager()

    def __str__(self):
        return f"{self.username} ({self.role})"






























































# from django.contrib.auth.models import AbstractUser
# from django.db import models
# from django.utils.translation import gettext_lazy as _


# class User(AbstractUser):
#     ROLE_PATIENT = "patient"
#     ROLE_DOCTOR = "doctor"
#     ROLE_ADMIN = "admin"

#     ROLE_CHOICES = (
#         (ROLE_PATIENT, "Patient"),
#         (ROLE_DOCTOR, "Doctor"),
#         (ROLE_ADMIN, "Admin"),
#     )

#     email = models.EmailField(_("email address"), unique=True)
#     role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=ROLE_PATIENT)
#     phone = models.CharField(max_length=20, blank=True)
#     address = models.CharField(max_length=255, blank=True)

#     REQUIRED_FIELDS = ["email"]

#     def __str__(self):
#         return f"{self.username} ({self.role})"
