<<<<<<< HEAD
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import CustomUser, InternshipRequest


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("University information", {"fields": ("student_id", "faculty")}),
    )


@admin.register(InternshipRequest)
class InternshipRequestAdmin(admin.ModelAdmin):
    list_display = ("company_name", "position", "student", "status")
    list_filter = ("status",)
    search_fields = ("company_name", "position", "student__username")
=======
from django.contrib import admin

# Register your models here.
>>>>>>> bc9402e45a7dcafe88edafd1810052362360dbbe
