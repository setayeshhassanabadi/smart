from django.contrib import admin
from .models import Class

@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):

    filter_horizontal = ("students",)

    list_display = (
        "title",
        "teacher",
        "start_time",
        "end_time",
        "capacity",
        "is_active",
    )