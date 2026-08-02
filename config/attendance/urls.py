from django.urls import path
from . import views

app_name = "attendance"

urlpatterns = [
    path("attendance/", views.student_attendance,name="attendance" ),
]