from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Staff


@admin.register(Staff)
class StaffAdmin(UserAdmin):
    # Account mutations must go through the audited application workflow.
    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    fieldsets = UserAdmin.fieldsets + (
        ("Stockroom", {"fields": ("full_name", "role", "shop", "supplier", "recovery_email")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Stockroom", {"fields": ("full_name", "email", "role", "shop", "supplier", "recovery_email")}),
    )
    list_display = ["username", "full_name", "role", "is_active"]
