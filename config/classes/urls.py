from django.urls import path
from . import views

app_name = "classes"

urlpatterns = [
    path("schedule/", views.student_schedule, name="schedule"),
]