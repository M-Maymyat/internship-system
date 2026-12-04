<<<<<<< HEAD

from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    student_id = models.CharField(max_length=20, blank=True, null=True)
    faculty = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.username} ({self.get_full_name() or 'User'})"


class InternshipRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
        related_name="internship_requests",
    )
    company_name = models.CharField(max_length=150)
    position = models.CharField(max_length=150)
    status = models.CharField(
        max_length=8, choices=Status.choices, default=Status.PENDING,
    )

    class Meta:
        ordering = ["-pk"]

    def __str__(self):
        return f"{self.company_name} – {self.position}"
=======

from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    student_id = models.CharField(max_length=20, blank=True, null=True)
    faculty = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.username} ({self.get_full_name() or 'User'})"
>>>>>>> bc9402e45a7dcafe88edafd1810052362360dbbe
