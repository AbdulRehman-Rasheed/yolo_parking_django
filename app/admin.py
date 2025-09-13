from django.contrib import admin
from .models import DetectionResult, Registration

admin.site.register(DetectionResult)
@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ("username", "email", "password")
