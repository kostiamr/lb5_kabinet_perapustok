from django.contrib import admin
from .models import Employee, Pass, AccessLog

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "position")
    search_fields = ("full_name", "position")

@admin.register(Pass)
class PassAdmin(admin.ModelAdmin):
    list_display = ("id", "number", "type", "status", "employee", "issued_at")
    list_filter = ("type", "status")
    search_fields = ("number", "employee__full_name")

@admin.register(AccessLog)
class AccessLogAdmin(admin.ModelAdmin):
    list_display = ("id", "pass_obj", "timestamp", "action", "note")
    list_filter = ("action", "timestamp")
    search_fields = ("pass_obj__number", "note")
