from django.contrib import admin
from .models import Attendance


admin.site.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('class_obj', 'date', 'status')
    list_filter = ('status', 'date')
    search_fields = ('class_obj__title',)