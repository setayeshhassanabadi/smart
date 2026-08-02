from django.contrib import admin
from django.utils.html import format_html
from .models import Teacher


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):

    list_display = (
        "image_preview",
        "full_name",
        "specialty",
        "phone",
        "is_featured",
        "is_active",
        "created_at",
    )

    list_filter = (
        "is_featured",
        "is_active",
        "created_at",
    )

    search_fields = (
        "full_name",
        "phone",
        "specialty",
    )

    ordering = ("full_name",)

    list_per_page = 20

    list_editable = (
        "is_featured",
        "is_active",
    )

    readonly_fields = (
        "created_at",
        "image_preview",
    )

    fieldsets = (
        ("اطلاعات مدرس", {
            "fields": (
                "image",
                "image_preview",
                "full_name",
                "phone",
            )
        }),

        ("اطلاعات آموزشی", {
            "fields": (
                "specialty",
                "bio",
            )
        }),

        ("تنظیمات", {
            "fields": (
                "is_featured",
                "is_active",
                "created_at",
            )
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="70" style="border-radius:10px;">',
                obj.image.url
            )
        return "❌"

    image_preview.short_description = "تصویر"