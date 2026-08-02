from django.contrib import admin
from .models import Payment


admin.site.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        'student',
        'class_obj',
        'total_fee',
        'paid_amount',
        'remaining',
        'date',
    )

    list_filter = ('class_obj', 'date')
    search_fields = ('student__name',)

    # این خط خیلی مهمه 👇
    def save_model(self, request, obj, form, change):
        obj.full_clean()   # clean() رو اجرا می‌کنه
        super().save_model(request, obj, form, change)