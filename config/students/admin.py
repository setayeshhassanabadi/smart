from django.contrib import admin
from .models import *

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        "full_name",
        "phone",
        "is_active",
        "created_at",
    )

    list_display_links = (
        "full_name",
    )

    list_filter = (
        "is_active",
        "created_at",
    )

    search_fields = (
        "full_name",
        "phone",
    )

    ordering = (
        "full_name",
    )

    list_per_page = 20

    save_on_top = True

    list_editable = (
        "is_active",
    )

    readonly_fields = (
        "created_at",
    )

    fieldsets = (

        ("👨‍🎓 اطلاعات دانش‌آموز", {
            "fields": (
                "full_name",
                "phone",
            )
        }),

        ("⚙️ تنظیمات", {
            "fields": (
                "is_active",
                "created_at",
            )
        }),

    )



from django.contrib import admin
from django.utils.html import format_html
from .models import Exam


@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):

    list_display = (
        "image_preview",
        "title",
        "student",
        "date",
    )

    list_display_links = (
        "title",
    )

    search_fields = (
        "title",
        "student__username",
        "student__phone",
    )

    list_filter = (
        "date",
    )

    ordering = (
        "-date",
    )

    list_per_page = 20

    save_on_top = True

    readonly_fields = (
        "image_preview",
    )

    fieldsets = (
        ("📝 اطلاعات آزمون", {
            "fields": (
                "title",
                "student",
                "date",
            )
        }),

        ("🖼 تصویر آزمون", {
            "fields": (
                "image",
                "image_preview",
            )
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="80" height="80" style="border-radius:10px;object-fit:cover;">',
                obj.image.url
            )
        return "بدون تصویر"

    image_preview.short_description = "پیش‌نمایش"



@admin.register(Homework)
class HomeworkAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "student",
        "due_date",
    )

    list_display_links = (
        "title",
    )

    search_fields = (
        "title",
        "description",
        "student__username",
        "student__phone",
    )

    list_filter = (
        "due_date",
    )

    ordering = (
        "-due_date",
    )

    list_per_page = 20

    save_on_top = True

    fieldsets = (

        ("📝 اطلاعات تکلیف", {
            "fields": (
                "title",
                "description",
            )
        }),

        ("👨‍🎓 دانش‌آموز", {
            "fields": (
                "student",
            )
        }),

        ("📅 زمان تحویل", {
            "fields": (
                "due_date",
            )
        }),

    )


@admin.register(ExamAnswer)
class ExamAnswerAdmin(admin.ModelAdmin):

    list_display = (
        "exam",
        "student",
        "created_at",
    )

    list_display_links = (
        "exam",
    )

    search_fields = (
        "exam__title",
        "student__username",
        "student__phone",
        "answer",
    )

    list_filter = (
        "created_at",
        "exam",
    )

    ordering = (
        "-created_at",
    )

    list_per_page = 20

    save_on_top = True

    readonly_fields = (
        "created_at",
    )

    fieldsets = (

        ("📝 اطلاعات پاسخ", {
            "fields": (
                "exam",
                "student",
            )
        }),

        ("📄 متن پاسخ", {
            "fields": (
                "answer",
            )
        }),

        ("🕒 اطلاعات ثبت", {
            "fields": (
                "created_at",
            )
        }),

    )



@admin.register(Receipt)
class ReceiptAdmin(admin.ModelAdmin):

    list_display = (
        "image_preview",
        "student",
        "status_badge",
        "created_at",
    )

    list_display_links = (
        "student",
    )

    search_fields = (
        "student__username",
        "student__phone",
    )

    list_filter = (
        "status",
        "created_at",
    )

    ordering = (
        "-created_at",
    )

    list_per_page = 20

    save_on_top = True

    list_editable = ()

    readonly_fields = (
        "created_at",
        "image_preview",
    )

    fieldsets = (

        ("👨‍🎓 اطلاعات دانش‌آموز", {
            "fields": (
                "student",
            )
        }),

        ("🖼 رسید پرداخت", {
            "fields": (
                "image",
                "image_preview",
            )
        }),

        ("💳 وضعیت پرداخت", {
            "fields": (
                "status",
                "created_at",
            )
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="80" height="80" style="border-radius:10px;object-fit:cover;border:2px solid #38bdf8;">',
                obj.image.url
            )
        return "بدون تصویر"

    image_preview.short_description = "رسید"

    def status_badge(self, obj):
        colors = {
            "pending": "#f59e0b",
            "accepted": "#22c55e",
            "rejected": "#ef4444",
        }

        labels = {
            "pending": "🟡 در انتظار بررسی",
            "accepted": "🟢 تأیید شده",
            "rejected": "🔴 رد شده",
        }

        return format_html(
            '<span style="background:{};color:white;padding:6px 12px;border-radius:20px;font-weight:bold;">{}</span>',
            colors[obj.status],
            labels[obj.status]
        )

    status_badge.short_description = "وضعیت"




@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):

    list_display = (
        "student",
        "subject",
        "score_badge",
        "created_at",
    )

    list_display_links = (
        "student",
    )

    search_fields = (
        "student__username",
        "student__phone",
        "subject",
    )

    list_filter = (
        "subject",
        "created_at",
    )

    ordering = (
        "-created_at",
    )

    list_per_page = 20

    save_on_top = True

    readonly_fields = (
        "created_at",
    )

    fieldsets = (

        ("👨‍🎓 اطلاعات دانش‌آموز", {
            "fields": (
                "student",
            )
        }),

        ("📚 اطلاعات نمره", {
            "fields": (
                "subject",
                "score",
                "description",
            )
        }),

        ("🕒 اطلاعات ثبت", {
            "fields": (
                "created_at",
            )
        }),

    )

    def score_badge(self, obj):

        if obj.score >= 17:
            color = "#16a34a"

        elif obj.score >= 10:
            color = "#f59e0b"

        else:
            color = "#dc2626"

        return f"{obj.score}"

    score_badge.short_description = "نمره"